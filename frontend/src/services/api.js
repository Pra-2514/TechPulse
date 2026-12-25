
import axios from "axios";

const api = axios.create({
    baseURL:
        import.meta.env.VITE_API_BASE_URL ||
        "http://127.0.0.1:8000",

    timeout: 20000,

    headers: {
        Accept: "application/json"
    }
});


// ==========================================
// Common API Request
// ==========================================

async function getData(url, params = {}, signal) {

    const response = await api.get(url, {
        params,
        signal
    });

    return response.data;
}


// ==========================================
// General News APIs
// ==========================================

export const getLatestNews = (params = {}, signal) =>
    getData("/api/news/latest", params, signal);

export const getGlobalNews = (params = {}, signal) =>
    getData("/api/news/global", params, signal);

export const getIndiaNews = (params = {}, signal) =>
    getData("/api/news/india", params, signal);

export const getTrendingNews = (params = {}, signal) =>
    getData("/api/news/trending", params, signal);


// ==========================================
// Latest Software News APIs
// ==========================================

export const getSoftwareNews = (params = {}, signal) =>
    getData("/api/news/software", params, signal);

export const getLatest24Hours = (params = {}, signal) =>
    getData("/api/news/latest-24h", params, signal);

export const getOfficialNews = (params = {}, signal) =>
    getData("/api/news/official", params, signal);

export const getOutageNews = (params = {}, signal) =>
    getData("/api/news/outages", params, signal);


// ==========================================
// Company News APIs
// ==========================================

export const getCompanies = (signal) =>
    getData("/api/news/companies", {}, signal);

export const getCompanyNews = (
    company,
    params = {},
    signal
) =>
    getData(
        `/api/news/company/${encodeURIComponent(company)}`,
        params,
        signal
    );


// ==========================================
// Official Technical Outages
// ==========================================

export const getOfficialOutages = (params = {}, signal) =>
    getData("/api/outages/latest", params, signal);

export const getActiveOutages = (signal) =>
    getData("/api/outages/active", {}, signal);

export const getOutageSources = (signal) =>
    getData("/api/outages/sources", {}, signal);


// ==========================================
// Search and Filters
// ==========================================

export const searchNews = (params = {}, signal) =>
    getData("/api/search", params, signal);

export const getCategories = (params = {}, signal) =>
    getData("/api/categories", params, signal);

export const getSources = (params = {}, signal) =>
    getData("/api/sources", params, signal);


// ==========================================
// Analytics APIs
// ==========================================

export const getAnalytics = () =>
    getData("/api/analytics/dashboard");

export const getCategoryAnalytics = () =>
    getData("/api/analytics/categories");

export const getSourceAnalytics = () =>
    getData("/api/analytics/sources");

export const getDailyAnalytics = (days = 7) =>
    getData("/api/analytics/daily", { days });


// ==========================================
// Technology Videos
// ==========================================

export const getVideos = (params = {}, signal) =>
    getData("/api/videos/latest", params, signal);


// ==========================================
// Technology History
// ==========================================

export const getHistoryEvents = (params = {}, signal) =>
    getData("/api/history/events", params, signal);

export const getHistoryCategories = (signal) =>
    getData("/api/history/categories", {}, signal);

export const getHistoryYears = (signal) =>
    getData("/api/history/years", {}, signal);


// ==========================================
// News Archive
// ==========================================

export const getArchivedNews = (params = {}, signal) =>
    getData("/api/archive/news", params, signal);

export const getArchiveYears = (signal) =>
    getData("/api/archive/years", {}, signal);

export const getArchiveStats = (signal) =>
    getData("/api/archive/stats", {}, signal);


// ==========================================
// Platform and Database APIs
// ==========================================

export const getHealth = () =>
    getData("/api/health");

export const getDatabaseStats = () =>
    getData("/api/database/stats");

export const getDatabaseStatus = () =>
    getData("/api/database/status");

export const getSchedulerStatus = () =>
    getData("/api/scheduler/status");

export const getPlatformInfo = () =>
    getData("/api/info");


export default api;
