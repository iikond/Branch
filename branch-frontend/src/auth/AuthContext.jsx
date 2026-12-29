
import {
    createContext,
    useContext,
    useEffect,
    useState
} from "react";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    // Проверяем существующую сессию при запуске
    useEffect(() => {
        async function checkAuth() {
            try {
                const response = await fetch("/api/auth/me", {
                    credentials: "include"
                });

                if (response.ok) {
                    const data = await response.json();
                    setUser(data);
                } else {
                    setUser(null);
                }
            } catch (error) {
                console.error("Ошибка проверки авторизации:", error);
                setUser(null);
            } finally {
                setLoading(false);
            }
        }

        checkAuth();
    }, []);

    async function login(username, password) {
        const response = await fetch("/api/auth/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            credentials: "include",
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Ошибка авторизации");
        }

        const userResponse = await fetch("/api/auth/me", {
            credentials: "include"
        });

        if (!userResponse.ok) {
            throw new Error("Не удалось получить данные пользователя");
        }

        const userData = await userResponse.json();
        setUser(userData);

        return userData;
    }

    async function register(formData) {
        const response = await fetch("/api/auth/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            credentials: "include",
            body: JSON.stringify(formData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Ошибка регистрации");
        }

        const userResponse = await fetch("/api/auth/me", {
            credentials: "include"
        });

        if (!userResponse.ok) {
            throw new Error("Не удалось получить данные пользователя");
        }

        const userData = await userResponse.json();
        setUser(userData);

        return userData;
    }

    async function logout() {
        const response = await fetch("/api/auth/logout", {
            method: "POST",
            credentials: "include"
        });

        if (!response.ok) {
            throw new Error("Не удалось выйти из аккаунта");
        }

        setUser(null);
    }

    return (
        <AuthContext.Provider
            value={{
                user,
                loading,
                isAuthenticated: Boolean(user),
                login,
                register,
                logout
            }}
        >
            {children}
        </AuthContext.Provider>
    );
}

export function useAuth() {
    const context = useContext(AuthContext);

    if (!context) {
        throw new Error("useAuth должен использоваться внутри AuthProvider");
    }

    return context;
}
