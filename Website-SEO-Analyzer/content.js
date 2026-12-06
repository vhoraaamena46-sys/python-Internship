
function analyzeSEO() {
    const title = document.title;

    const description = document.querySelector(
        'meta[name="description"]'
    )?.content || "";

    const headings = Array.from(
        document.querySelectorAll("h1, h2, h3")
    ).map(heading => ({
        tag: heading.tagName,
        text: heading.innerText.trim()
    }));

    const images = Array.from(
        document.querySelectorAll("img")
    ).map(image => ({
        src: image.src,
        alt: image.getAttribute("alt")
    }));

    const links = Array.from(
        document.querySelectorAll("a[href]")
    ).map(link => link.href);

    return {
        title,
        description,
        headings,
        images,
        links
    };
}

analyzeSEO();
