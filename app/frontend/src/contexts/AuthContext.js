import { createContext, createElement, useEffect, useMemo, useState } from "react";
import { getCurrentUser } from "../services/auth.services";

export const AuthContext = createContext();

export function AuthProvider({ children }) {

    const [user, setUser] = useState(null);
    const [token, setToken] = useState(localStorage.getItem("token"));
    const [isReady, setIsReady] = useState(false);

    useEffect(() => {
        const restoreSession = async () => {
            const savedToken = localStorage.getItem("token");
            const savedUser = localStorage.getItem("user");

            if (savedToken && savedUser) {
                setToken(savedToken);
                setUser(JSON.parse(savedUser));
            }

            if (savedToken) {
                try {
                    const freshUser = await getCurrentUser();
                    localStorage.setItem("user", JSON.stringify(freshUser));
                    setUser(freshUser);
                } catch {
                    localStorage.removeItem("token");
                    localStorage.removeItem("user");
                    setToken(null);
                    setUser(null);
                }
            }

            setIsReady(true);
        };

        restoreSession();
    }, []);

    const loginUser = (data) => {

        localStorage.setItem(
            "token",
            data.access_token
        );

        localStorage.setItem(
            "user",
            JSON.stringify(data.user)
        );

        setToken(data.access_token);
        setUser(data.user);
    };

    const logout = () => {

        localStorage.removeItem("token");
        localStorage.removeItem("user");

        setUser(null);
        setToken(null);
    };

    const value = useMemo(
        () => ({
            user,
            token,
            loginUser,
            logout,
            isReady,
            isAuthenticated: !!user,
            role: user?.role,
            hasRole: (roles) => roles.includes(user?.role),
        }),
        [user, token, isReady]
    );

    return createElement(
        AuthContext.Provider,
        { value },
        children
    );

}
