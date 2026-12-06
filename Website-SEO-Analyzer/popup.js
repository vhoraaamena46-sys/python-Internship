
const analyzeBtn = document.getElementById("analyzeBtn");
const results = document.getElementById("results");
const checkLinks = document.getElementById("checkLinks");

// Connect the Analyze button
analyzeBtn.addEventListener("click", analyzePage);

// Display results safely
function showResult(title, status, message, suggestion) {
    const item = document.createElement("div");
    item.className = "result-item";

    const heading = document.createElement("h3");
    heading.textContent = title;

    const statusText = document.createElement("p");
    statusText.className = status;
    statusText.textContent = status.toUpperCase();

    const messageText = document.createElement("p");
    messageText.textContent = message;

    const suggestionText = document.createElement("small");
    suggestionText.textContent = suggestion;

    item.append(
        heading,
        statusText,
        messageText,
        suggestionText
    );

    results.appendChild(item);
}

// Check one link through background.js
function checkWebsiteLink(url) {
    return new Promise(resolve => {
        const timeout = setTimeout(() => {
            resolve({
                status: "could-not-check",
                message: "Link check timed out."
            });
        }, 8000);

        chrome.runtime.sendMessage(
            {
                action: "CHECK_LINK",
                url: url
            },
            response => {
                clearTimeout(timeout);

                if (chrome.runtime.lastError) {
                    resolve({
                        status: "could-not-check",
                        message: "Background service unavailable."
                    });
                    return;
                }

                resolve(response || {
                    status: "could-not-check",
                    message: "No response received."
                });
            }
        );
    });
}

// Main analyzer
async function analyzePage() {
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";

    results.innerHTML = "<p>Analyzing webpage. Please wait...</p>";

    try {
        const [tab] = await chrome.tabs.query({
            active: true,
            currentWindow: true
        });

        if (!tab || !tab.id ||
            !/^https?:\/\//i.test(tab.url || "")) {
            results.innerHTML =
                "<p>Please open a normal HTTP or HTTPS website.</p>";
            return;
        }

        // Read webpage information
        const response = await chrome.scripting.executeScript({
            target: { tabId: tab.id },
            func: () => {
                const title = document.title || "";

                const description =
                    document.querySelector(
                        'meta[name="description"]'
                    )?.content?.trim() || "";

                const headings = Array.from(
                    document.querySelectorAll(
                        "h1, h2, h3, h4, h5, h6"
                    )
                ).map(heading => ({
                    level: Number(
                        heading.tagName.substring(1)
                    ),
                    text: heading.innerText.trim()
                }));

                const images = Array.from(
                    document.images
                ).map(image => ({
                    alt: image.getAttribute("alt")
                }));

                const links = Array.from(
                    document.querySelectorAll("a[href]")
                ).map(link => ({
                    url: link.href,
                    text: link.innerText.trim() || link.href
                })).filter(link => {
                    try {
                        return ["http:", "https:"].includes(
                            new URL(link.url).protocol
                        );
                    } catch {
                        return false;
                    }
                });

                return {
                    title,
                    description,
                    headings,
                    images,
                    links: links.slice(0, 5),
                    totalLinks: links.length
                };
            }
        });

        const data = response?.[0]?.result;

        if (!data) {
            throw new Error(
                "Could not read webpage information."
            );
        }

        results.innerHTML = "";

        // 1. Page Title
        showResult(
            "Page Title",
            data.title ? "pass" : "review",
            data.title || "Page title is missing.",
            "Add a meaningful page title."
        );

        // 2. Meta Description
        showResult(
            "Meta Description",
            data.description ? "pass" : "review",
            data.description || "Meta description is missing.",
            "Add a useful meta description."
        );

        // 3. H1 Heading
        const h1Count = data.headings.filter(
            heading => heading.level === 1
        ).length;

        showResult(
            "H1 Heading",
            h1Count === 1 ? "pass" : "review",
            `Found ${h1Count} H1 headings.`,
            "Review the main heading of the page."
        );

        // 4. Empty Headings
        const emptyHeadings = data.headings.filter(
            heading => !heading.text
        ).length;

        showResult(
            "Empty Headings",
            emptyHeadings === 0 ? "pass" : "review",
            `Found ${emptyHeadings} empty headings.`,
            "Add meaningful text to headings."
        );

        // 5. Heading Structure
        let skipped = false;
        let previousLevel = 0;

        for (const heading of data.headings) {
            if (
                previousLevel > 0 &&
                heading.level > previousLevel + 1
            ) {
                skipped = true;
                break;
            }

            previousLevel = heading.level;
        }

        showResult(
            "Heading Structure",
            skipped ? "review" : "pass",
            skipped
                ? "Some heading levels may be skipped."
                : "No skipped heading levels detected.",
            "Keep headings in a logical order."
        );

        // 6. Image Alt Text
        const missingAlt = data.images.filter(
            image => !image.alt || !image.alt.trim()
        ).length;

        showResult(
            "Image Alt Text",
            missingAlt === 0 ? "pass" : "review",
            `${missingAlt} images have missing or empty alt text.`,
            "Add descriptive alt text to informative images."
        );

        // 7. Link Count
        showResult(
            "Links Found",
            "pass",
            `Found ${data.totalLinks} HTTP/HTTPS links.`,
            "Review important page destinations."
        );

        // 8. Optional Link Checking
        if (checkLinks.checked) {
            const selectedLinks = data.links;

            if (selectedLinks.length === 0) {
                showResult(
                    "Link Check",
                    "could-not-check",
                    "No HTTP/HTTPS links were found.",
                    "Check whether the page contains links."
                );
            } else {
                showResult(
                    "Link Check",
                    "pass",
                    `Checking ${selectedLinks.length} links.`,
                    "Review individual link responses below."
                );

                const linkResults = await Promise.all(
                    selectedLinks.map(link =>
                        checkWebsiteLink(link.url)
                    )
                );

                linkResults.forEach((result, index) => {
                    const link = selectedLinks[index];

                    showResult(
                        "Link: " + link.text,
                        result.status,
                        link.url + " - " + result.message,
                        "Open the link and verify its destination."
                    );
                });
            }
        } else {
            showResult(
                "Link Check",
                "could-not-check",
                "Optional link checking was not selected.",
                "Enable Check links to investigate selected links."
            );
        }

    } catch (error) {
        console.error("SEO Analyzer Error:", error);

        results.innerHTML = "";

        showResult(
            "Analysis Error",
            "review",
            error.message || "Something went wrong.",
            "Check the extension permissions and browser console."
        );

    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Analyze Website";
    }
}
