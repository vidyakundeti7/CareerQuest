export function getCurrentUser() {

    const user = localStorage.getItem(
        "careerquest_user"
    );

    if (!user)
        return null;

    return JSON.parse(user);
}

export function logoutUser() {

    localStorage.removeItem(
        "careerquest_user"
    );

}