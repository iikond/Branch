import { useState, useEffect } from "react"
import "./Notes.css"

function Notes() {
    const [notes, setNotes] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch("http://localhost:5173/api/notes/all")
            .then(res => res.json())
            .then(data => {
                setNotes(data);
                setLoading(false);
            })
            .catch(err => {
                console.error("Ошибка загрузки заметок:", err);
                setLoading(false);
            });
    }, []);

    return (
        <section className="notesPage">
            <div className="notesHeader">
                <h1>Мои заметки</h1>
                <button type="button" className="createNoteBtn"><p>Создать заметку</p></button>
            </div>

            {loading ? (
                <p className="notesStatus">Загрузка заметок...</p>
            ) : notes.length === 0 ? (
                <p className="notesStatus">У вас пока нет заметок</p>
            ) : (
                <div className="notes">
                    {notes.map(note => (
                        <div className="note" key={note.id}>
                            <h3>{note.header}</h3>
                            <p>{note.text}</p>
                        </div>
                    ))}
                </div>
            )}
        </section>
    )
}

export default Notes;