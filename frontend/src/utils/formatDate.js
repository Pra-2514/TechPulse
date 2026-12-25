
const TIME_ZONE = "Asia/Kolkata";


// ==========================================
// Validate Date
// ==========================================

function parseDate(value) {

    if (!value) {
        return null;
    }

    const date = new Date(value);

    if (Number.isNaN(date.getTime())) {
        return null;
    }

    return date;
}


// ==========================================
// Format Publication Date
// ==========================================

export function formatDate(value) {

    const date = parseDate(value);

    if (!date) {
        return "Date unavailable";
    }

    return new Intl.DateTimeFormat("en-IN", {
        day: "numeric",
        month: "long",
        year: "numeric",
        timeZone: TIME_ZONE
    }).format(date);
}


// ==========================================
// Format Publication Time
// ==========================================

export function formatTime(value) {

    const date = parseDate(value);

    if (!date) {
        return "Time unavailable";
    }

    const time = new Intl.DateTimeFormat("en-IN", {
        hour: "2-digit",
        minute: "2-digit",
        hour12: true,
        timeZone: TIME_ZONE
    }).format(date);

    return `${time.toUpperCase()} IST`;
}


// ==========================================
// Combined Date and Time
// ==========================================

export function formatDateTime(value) {

    if (!parseDate(value)) {
        return "Publication date unavailable";
    }

    return `${formatDate(value)} | ${formatTime(value)}`;
}


// ==========================================
// Relative Publication Time
// ==========================================

export function timeAgo(value) {

    const date = parseDate(value);

    if (!date) {
        return "Publication time unavailable";
    }

    const seconds = Math.floor(
        (Date.now() - date.getTime()) / 1000
    );

    if (seconds < 0) {
        return "Future publication timestamp";
    }

    if (seconds < 60) {
        return "Just now";
    }

    const minutes = Math.floor(seconds / 60);

    if (minutes < 60) {
        return `${minutes} min ago`;
    }

    const hours = Math.floor(minutes / 60);

    if (hours < 24) {
        return `${hours} hour${hours === 1 ? "" : "s"} ago`;
    }

    const days = Math.floor(hours / 24);

    if (days < 7) {
        return `${days} day${days === 1 ? "" : "s"} ago`;
    }

    return formatDate(value);
}


// ==========================================
// Check Latest 24 Hours
// ==========================================

export function isLatest24Hours(value) {

    const date = parseDate(value);

    if (!date) {
        return false;
    }

    const difference = Date.now() - date.getTime();

    return (
        difference >= 0 &&
        difference <= 24 * 60 * 60 * 1000
    );
}


export default formatDate;
