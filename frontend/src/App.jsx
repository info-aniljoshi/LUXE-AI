import { useState } from "react";
import axios from "axios";
import { motion } from "framer-motion";

export default function App() {

  const [room, setRoom] = useState("Standard");
  const [season, setSeason] = useState("Summer");
  const [guests, setGuests] = useState(2);

  const [price, setPrice] = useState(null);
  const [loading, setLoading] = useState(false);

  const predictPrice = async () => {

    try {

      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:5000/predict",
        {
          room,
          season,
          guests
        }
      );

      setPrice(response.data.predicted_price);

    } catch (error) {

      console.log(error);
      alert("Backend connection failed");

    } finally {

      setLoading(false);

    }
  };

  return (
    <div className="container">

      <motion.div
        className="card"
        initial={{ opacity: 0, y: 40 }}
        animate={{ opacity: 1, y: 0 }}
      >

        <h1>LUXE AI</h1>
        <p>Smart Hotel Pricing Engine</p>

        <div className="form-group">
          <label>Room Type</label>

          <select
            value={room}
            onChange={(e) => setRoom(e.target.value)}
          >
            <option>Standard</option>
            <option>Deluxe</option>
            <option>Suite</option>
            <option>Presidential</option>
          </select>
        </div>

        <div className="form-group">
          <label>Season</label>

          <select
            value={season}
            onChange={(e) => setSeason(e.target.value)}
          >
            <option>Summer</option>
            <option>Winter</option>
            <option>Peak</option>
          </select>
        </div>

        <div className="form-group">
          <label>Guests</label>

          <input
            type="number"
            value={guests}
            onChange={(e) => setGuests(e.target.value)}
          />
        </div>

        <button onClick={predictPrice}>
          {loading ? "Predicting..." : "Predict Price"}
        </button>

        {price && (
          <motion.div
            className="result"
            initial={{ scale: 0.8 }}
            animate={{ scale: 1 }}
          >
            Predicted Price: Rs {price}
          </motion.div>
        )}

      </motion.div>

    </div>
  );
}