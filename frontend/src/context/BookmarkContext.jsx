
import {
    createContext,
    useContext,
    useState,
    useEffect
} from "react";

const BookmarkContext = createContext(null);

const STORAGE_KEY = "techpulse_bookmarks";


function loadBookmarks() {
    try {
        const stored = JSON.parse(
            localStorage.getItem(STORAGE_KEY) || "[]"
        );

        return Array.isArray(stored)
            ? stored.filter(item => item?.url)
            : [];

    } catch {
        return [];
    }
}


export function BookmarkProvider({ children }) {

    const [bookmarks, setBookmarks] = useState(loadBookmarks);

    const [storageError, setStorageError] = useState(false);


    useEffect(() => {

        try {

            localStorage.setItem(
                STORAGE_KEY,
                JSON.stringify(bookmarks)
            );

            setStorageError(false);

        } catch {

            setStorageError(true);

        }

    }, [bookmarks]);


    function isBookmarked(url) {

        return bookmarks.some(
            article => article.url === url
        );

    }


    function addBookmark(article) {

        if (!article?.url) return;

        setBookmarks(previous => {

            if (previous.some(
                item => item.url === article.url
            )) {
                return previous;
            }

            return [
                {
                    ...article,
                    saved_at: new Date().toISOString()
                },
                ...previous
            ];

        });

    }


    function removeBookmark(url) {

        setBookmarks(previous =>
            previous.filter(article => article.url !== url)
        );

    }


    function toggleBookmark(article) {

        if (!article?.url) return;

        setBookmarks(previous => {

            const exists = previous.some(
                item => item.url === article.url
            );

            if (exists) {

                return previous.filter(
                    item => item.url !== article.url
                );

            }

            return [
                {
                    ...article,
                    saved_at: new Date().toISOString()
                },
                ...previous
            ];

        });

    }


    function clearBookmarks() {

        setBookmarks([]);

    }


    return (

        <BookmarkContext.Provider
            value={{
                bookmarks,
                bookmarkCount: bookmarks.length,
                isBookmarked,
                addBookmark,
                removeBookmark,
                toggleBookmark,
                clearBookmarks,
                storageError
            }}
        >

            {children}

        </BookmarkContext.Provider>

    );

}


export function useBookmarks() {

    const context = useContext(BookmarkContext);

    if (!context) {

        throw new Error(
            "useBookmarks must be used inside BookmarkProvider"
        );

    }

    return context;

}


export default BookmarkProvider;
