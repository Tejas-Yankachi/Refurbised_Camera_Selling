document.addEventListener("DOMContentLoaded", () => {
  const tokenInput = document.querySelector("input[name='puzzle_token']");

  // Sequence puzzle (register page)
  const seqContainer = document.getElementById("sequence-puzzle");
  const seqStatus = document.getElementById("sequence-status");
  if (seqContainer && seqStatus && tokenInput) {
    const required = ["2", "5", "3"];
    let current = [];

    const resetSeq = () => {
      current = [];
      tokenInput.value = "";
      seqStatus.textContent = "Locked";
      seqContainer.querySelectorAll(".seq-node").forEach((node) => {
        node.classList.remove("active");
      });
    };

    seqContainer.querySelectorAll(".seq-node").forEach((node) => {
      node.addEventListener("click", () => {
        const val = node.dataset.val;
        current.push(val);
        node.classList.add("active");

        if (current.length === required.length) {
          const matches = required.every((v, idx) => current[idx] === v);
          if (matches) {
            seqStatus.textContent = "Unlocked";
            tokenInput.value = "solved";
          } else {
            seqStatus.textContent = "Try again";
            resetSeq();
          }
        }
      });
    });
  }

  // Dial puzzle (used on login page)
  const dial = document.getElementById("dial");
  const dialKnob = document.getElementById("dial-knob");
  const dialStatus = document.getElementById("dial-status");
  const dialIndicator = document.querySelector(".dial-indicator");

  if (dial && dialKnob && dialStatus && dialIndicator && tokenInput) {
    let draggingDial = false;
    let startAngle = 0;
    let currentAngle = 0;
    const targetAngle = 210; // target zone near 210deg
    const tolerance = 12;

    const getAngle = (clientX, clientY) => {
      const rect = dial.getBoundingClientRect();
      const cx = rect.left + rect.width / 2;
      const cy = rect.top + rect.height / 2;
      const dx = clientX - cx;
      const dy = clientY - cy;
      const angle = (Math.atan2(dy, dx) * 180) / Math.PI + 180;
      return angle;
    };

    const updateDial = (angle) => {
      currentAngle = angle;
      dialKnob.style.transform = `rotate(${angle}deg)`;
      dialIndicator.style.transform = `rotate(${angle}deg)`;
    };

    const checkSolved = () => {
      const within = Math.abs(currentAngle - targetAngle) <= tolerance;
      if (within) {
        dialKnob.classList.add("solved");
        dialStatus.textContent = "Unlocked";
        tokenInput.value = "solved";
      } else {
        dialKnob.classList.remove("solved");
        dialStatus.textContent = "Locked";
        tokenInput.value = "";
      }
    };

    dialKnob.addEventListener("mousedown", (e) => {
      draggingDial = true;
      startAngle = getAngle(e.clientX, e.clientY);
      e.preventDefault();
    });

    document.addEventListener("mousemove", (e) => {
      if (!draggingDial) return;
      const angle = getAngle(e.clientX, e.clientY);
      updateDial(angle);
      checkSolved();
    });

    document.addEventListener("mouseup", () => {
      draggingDial = false;
    });

    dialKnob.addEventListener("touchstart", (e) => {
      draggingDial = true;
      startAngle = getAngle(e.touches[0].clientX, e.touches[0].clientY);
    });
    document.addEventListener("touchmove", (e) => {
      if (!draggingDial) return;
      const angle = getAngle(e.touches[0].clientX, e.touches[0].clientY);
      updateDial(angle);
      checkSolved();
    });
    document.addEventListener("touchend", () => {
      draggingDial = false;
    });
  }
});

