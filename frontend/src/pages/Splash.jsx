import { useNavigate } from "react-router-dom";
import { useEffect } from "react";

function Splash() {
  const navigate = useNavigate();

  // 🔊 Play Welcome voice when page opens
  useEffect(() => {
    const welcome = new Audio("/sounds/Welcome.mp3");
    welcome.play();

    return () => {
      welcome.pause();
      welcome.currentTime = 0;
    };
  }, []);

  const startAdventure = () => {
    // 🎤 Play Start Adventure voice
    const startVoice = new Audio("/sounds/StartAdventure.mp3");

    startVoice.play();

    startVoice.onended = () => {
      // 🎵 Start background music
      if (!window.backgroundMusic) {
        const bg = new Audio("/sounds/background.mp3");
        bg.loop = true;
        bg.volume = 0.25;
        bg.play();

        window.backgroundMusic = bg;
      }

      navigate("/register");
    };
  };

  return (
    <div className="screen">
      <div className="splash-card">

        <div className="logo-section">
          <h1
            style={{
              fontSize: "72px",
              fontWeight: "900",
              color: "#fff",
              marginBottom: "10px",
              textShadow: "0 0 25px rgba(150,100,255,.6)"
            }}
          >
            CareerQuest 🚀
          </h1>

          <p
            style={{
              fontSize: "30px",
              color: "#eee",
              marginBottom: "40px"
            }}
          >
            AI-Powered Career Exploration Toy
          </p>
        </div>

        <button
          className="primary-btn"
          style={{
            width: "360px",
            height: "80px",
            fontSize: "30px"
          }}
          onClick={startAdventure}
        >
          Start Adventure 🚀
        </button>

      </div>
    </div>
  );
}

export default Splash;