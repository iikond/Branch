
import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../../auth/AuthContext";
import "./Register.css"

export default function Register() {
    const { register } = useAuth();
    const navigate = useNavigate();

    const [form, setForm] = useState({
        username: "",
        display_name: "",
        email: "",
        password: ""
    });

    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);

    function handleChange(event) {
        const { name, value } = event.target;

        setForm(prev => ({
            ...prev,
            [name]: value
        }));
    }

    async function handleSubmit(event) {
        event.preventDefault();

        setError("");
        setLoading(true);

        try {
            await register(form);
            navigate("/", { replace: true });
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    }

    return (
        <section className="authPage">
            <form onSubmit={handleSubmit}>
                <h1>Создать аккаунт</h1>

                <div className="fieldsGroup">
                    <input
                        type="text"
                        name="username"
                        placeholder="Никнейм"
                        value={form.username}
                        onChange={handleChange}
                        minLength={3}
                        maxLength={32}
                        required
                    />

                    <input
                        type="text"
                        name="display_name"
                        placeholder="Отображаемое имя"
                        value={form.display_name}
                        onChange={handleChange}
                        maxLength={64}
                        required
                    />

                    <input
                        type="email"
                        name="email"
                        placeholder="Электронная почта"
                        value={form.email}
                        onChange={handleChange}
                        required
                    />

                    <input
                        type="password"
                        name="password"
                        placeholder="Пароль"
                        value={form.password}
                        onChange={handleChange}
                        minLength={12}
                        maxLength={256}
                        required
                    />
                </div>

                {error && (
                    <p className="error">{error}</p>
                )}

                <button type="submit" disabled={loading}>
                    {loading ? "Создаём аккаунт..." : "Зарегистрироваться"}
                </button>

                <p>
                    Уже есть аккаунт? <Link to="/login">Войти</Link>
                </p>
            </form>
        </section>
    );
}
