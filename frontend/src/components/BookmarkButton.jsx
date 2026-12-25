
import {
    Bookmark,
    BookmarkCheck
} from "lucide-react";

import {
    useBookmarks
} from "../context/BookmarkContext";


export default function BookmarkButton({ article }) {

    const {
        isBookmarked,
        toggleBookmark
    } = useBookmarks();

    const saved = isBookmarked(article?.url);

    return (

        <button

            type="button"

            disabled={!article?.url}

            onClick={() => toggleBookmark(article)}

            aria-pressed={saved}

            aria-label={
                saved
                    ? "Remove bookmark"
                    : "Save article"
            }

            title={
                saved
                    ? "Remove bookmark"
                    : "Save article"
            }

            className={`
                flex items-center justify-center
                gap-2 px-3 py-2
                rounded-lg border
                text-sm font-medium
                transition-all
                disabled:opacity-50

                ${saved
                    ? "bg-blue-50 border-blue-300 text-blue-700"
                    : "bg-white border-slate-200 text-slate-600 hover:bg-blue-50 hover:text-blue-600"}
            `}

        >

            {saved ? (

                <BookmarkCheck
                    size={18}
                    fill="currentColor"
                />

            ) : (

                <Bookmark size={18} />

            )}

            {saved ? "Saved" : "Save"}

        </button>

    );

}
