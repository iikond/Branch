import {
    BrowserRouter,
    Routes,
    Route,
    Navigate
} from "react-router-dom";

import { AuthProvider } from "./auth/AuthContext";
import ProtectedRoute from "./auth/ProtectedRoute";

import MainLayout from "./layouts/MainLayout";

import Login from "./pages/Login/Login";
import Register from "./pages/Register/Register";

import Board from "./pages/Board/Board";
import Chats from "./pages/Chats/Chats";
import Notes from "./pages/Notes/Notes";
import Tasks from "./pages/Tasks/Tasks";
import Profile from "./pages/Profile/Profile";

function App() {
    return (
        <BrowserRouter>
            <AuthProvider>
                <Routes>
                    {/* Публичные страницы */}
                    <Route path="/login" element={<Login />} />
                    <Route path="/register" element={<Register />} />

                    {/* Защищённая часть приложения */}
                    <Route element={<ProtectedRoute />}>
                        <Route element={<MainLayout />}>
                            <Route path="/" element={<Board />} />
                            <Route path="/chats" element={<Chats />} />
                            <Route path="/notes" element={<Notes />} />
                            <Route path="/tasks" element={<Tasks />} />
                            <Route path="profile" element={<Profile />} />
                        </Route>
                    </Route>

                    <Route path="*" element={<Navigate to="/" replace />} />
                </Routes>
            </AuthProvider>
        </BrowserRouter>
    );
}

export default App;