import api from "./api";
import { getCurrentUser } from "./userService";

export const getMission = async (
  age,
  career,
  journey,
  level,
  taskType
) => {

  const user = getCurrentUser();

  if (!user) {
    throw new Error("No user logged in");
  }

  const response = await api.post(
    "/mission",
    {
      user_id: user.id,
      age,
      career,
      journey,
      level,
      taskType
    }
  );

  return response.data;
};