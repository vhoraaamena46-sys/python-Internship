
chrome.runtime.onMessage.addListener(
    (message, sender, sendResponse) => {

        if (message.action !== "CHECK_LINK") {
            return;
        }

        checkLink(message.url)
            .then(result => sendResponse(result))
            .catch(error => {
                sendResponse({
                    status: "could-not-check",
                    message: error.message || "Unable to check link."
                });
            });

        return true;
    }
);

async function checkLink(url) {
    let parsedUrl;

    try {
        parsedUrl = new URL(url);
    } catch {
        return {
            status: "could-not-check",
            message: "Invalid URL."
        };
    }

    if (!["http:", "https:"].includes(parsedUrl.protocol)) {
        return {
            status: "could-not-check",
            message: "Only HTTP and HTTPS links are supported."
        };
    }

    const controller = new AbortController();

    const timeout = setTimeout(() => {
        controller.abort();
    }, 7000);

    try {
        const response = await fetch(parsedUrl.href, {
            method: "GET",
            headers: {
                Range: "bytes=0-0"
            },
            redirect: "follow",
            signal: controller.signal
        });

        if (response.ok) {
            return {
                status: "pass",
                message: `HTTP ${response.status} - Link responded successfully.`
            };
        }

        return {
            status: "review",
            message: `HTTP ${response.status} - Check this destination.`
        };

    } catch (error) {
        return {
            status: "could-not-check",
            message: error.name === "AbortError"
                ? "Request timed out."
                : "Network error or request blocked."
        };

    } finally {
        clearTimeout(timeout);
    }
}
