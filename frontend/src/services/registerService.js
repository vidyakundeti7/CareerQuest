import axios from "axios";

const API_BASE_URL = "http://127.0.0.1:8000";

export const registerUser = async (userData) => {

  try {

    const response = await axios.post(
      `${API_BASE_URL}/register`,
      {
        name: userData.name,
        age: Number(userData.age)
      }
    );

    // ⭐ Save logged-in child
    localStorage.setItem(
      "careerquest_user",
      JSON.stringify(response.data)
    );

    return response.data;

  } catch (error) {

    console.error(error);

    throw error;
  }

};

export const loginUser = async (userData) => {

  return await registerUser(userData);

};