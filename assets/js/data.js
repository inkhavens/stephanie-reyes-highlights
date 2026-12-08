/* ==========================================================================
   SITE CONTENT
   Everything that changes over time lives here. Add to these lists and every
   page updates by itself. No other file needs editing for new content.
   ========================================================================== */
window.SR = {
  player: {
    first: "Stephanie",
    last: "Reyes",
    position: "Center Midfield",
    role: "Box to box",
    club: "i2i International Soccer Academy",
    location: "Newcastle, England",
    nationality: ["Mexican", "American"],
    email: "stephnreyes@gmail.com",
    whatsapp: "+1 702 686 7783",
    whatsappLink: "https://wa.me/17026867783",
    video: "Stephanie_Reyes_Highlights.mp4",
    poster: "poster.jpg",
    fullDownload: "https://github.com/inkhavens/stephanie-reyes-highlights/releases/download/v1/Stephanie_Reyes_Highlights_Full_1080p.mp4",
    cvPdf: "assets/docs/Stephanie_Reyes_CV.pdf",
    cvJpg: "assets/docs/Stephanie_Reyes_CV.jpg"
  },

  bio: "A box to box center midfielder and team captain at i2i International Soccer Academy in England, named Player of the Year 2025. Comfortable on both feet, she links play from deep, drives forward with the ball, arrives in the box to finish chances and works relentlessly to win the ball back. A vocal leader with academy, varsity and university level experience across the USA and England, ready for her next challenge.",

  honours: [
    { icon: "star", title: "Player of the Year", sub: "2025", tone: "gold" },
    { icon: "c", title: "Team Captain", sub: "i2i International Soccer Academy", tone: "blue" },
    { icon: "cup", title: "BUCS Northern Conference", sub: "Finals champions", tone: "red" }
    // ADD: { icon: "cup", title: "Name of the award", sub: "Year or detail", tone: "gold" },
  ],

  stats: [
    { value: 6.3, decimals: 1, unit: "MI", label: "Avg distance per 90", sub: "10.1 km per 90" },
    { value: 17.1, decimals: 1, unit: "MPH", label: "Top speed", sub: "27.5 km/h" },
    { value: 24, decimals: 0, unit: "", label: "Clips in the reel", sub: "Shooting, passing, defending" },
    { value: 2, decimals: 0, unit: "", label: "Nationalities", sub: "Mexico and USA" }
    // ADD: { value: 12, decimals: 0, unit: "", label: "Goals", sub: "Season 2025" },
  ],

  /* Season by season numbers. Leave a value as null to show a dash. */
  seasons: [
    { season: "2025/26", club: "i2i International Soccer Academy", apps: null, goals: null, assists: null, minutes: null },
    { season: "2024/25", club: "i2i International Soccer Academy", apps: null, goals: null, assists: null, minutes: null }
    // ADD: { season: "2023/24", club: "Club name", apps: 20, goals: 5, assists: 7, minutes: 1650 },
  ],

  clubs: [
    { name: "i2i International Soccer Academy", years: "2022 to now", league: "NERWFL and BUCS", country: "England", logo: "assets/img/logos/i2i_logo_white.webp", current: true, notes: "Team captain. Player of the Year 2025." },
    { name: "Palo Verde High School", years: "2021 to 2022", league: "Varsity", country: "USA", logo: "assets/img/logos/logo_palo_verde.webp" },
    { name: "Albion SC Las Vegas", years: "2020 to 2022", league: "Girls Academy League", country: "USA", logo: "assets/img/logos/logo_albion.webp" },
    { name: "Las Vegas Sports Academy", years: "2017 to 2020", league: "National League", country: "USA", logo: "assets/img/logos/logo_lvsa.webp" }
    // ADD a new club at the top of this list.
  ],

  skills: [
    { name: "Vision and passing range", text: "Switches play and finds runners between the lines." },
    { name: "Ball carrying", text: "Drives through midfield to break pressure." },
    { name: "Finishing from midfield", text: "Arrives late in the box to shoot." },
    { name: "Pressing and ball winning", text: "Wins it back high and quickly." },
    { name: "Two footed", text: "Right footed and comfortable with her left." },
    { name: "Leadership", text: "Captain who organises and drives standards." }
  ],

  /* Attribute bars on the Stats page. Leave empty to hide that block.
     value is out of 100 */
  attributes: [
    // ADD: { name: "Passing", value: 88 },
  ],

  languages: [
    { name: "English", level: "Fluent", dots: 5 },
    { name: "Spanish", level: "Conversational", dots: 3 }
  ],

  /* Chapters of the highlight reel, in seconds */
  chapters: [
    { t: 0, label: "Intro", desc: "Player card" },
    { t: 11, label: "Top plays", desc: "Six best moments" },
    { t: 57.9, label: "Finishing", desc: "Shots and goals" },
    { t: 104.7, label: "Playmaking", desc: "Passing and dribbling" },
    { t: 198.5, label: "Defending", desc: "Winning the ball back" }
  ],

  /* Extra single clips for the Highlights page. Put the mp4 in assets/video/ */
  clips: [
    // ADD: { title: "Goal vs Club Name", date: "Jan 2027", src: "assets/video/goal1.mp4", poster: "assets/video/goal1.jpg", tag: "Goal" },
  ],

  /* News and updates, newest first */
  news: [
    { date: "December 2026", tag: "Video", title: "New highlight reel released", text: "Twenty four clips of shooting, passing and defending from the season, with every clip tracked so you can follow Stephanie the whole way.", link: "highlights.html", image: "assets/img/gallery/dribble_s.webp" },
    { date: "2025", tag: "Award", title: "Named Player of the Year", text: "Stephanie was named Player of the Year 2025 at i2i International Soccer Academy while captaining the side.", link: "stats.html", image: "assets/img/gallery/trophy_s.webp" }
    // ADD: { date: "Month Year", tag: "Match", title: "Headline", text: "Short story.", link: "", image: "assets/img/gallery/name_s.webp" },
  ],

  /* Gallery. cat is match, training or honours */
  gallery: [
    { key: "sunset", cat: "training", caption: "Training under a Newcastle sunset", w: 1334, h: 2000 },
    { key: "trophy", cat: "honours", caption: "BUCS Northern Conference Finals champions", w: 2000, h: 1333 },
    { key: "dribble", cat: "match", caption: "Driving forward with the captain armband", w: 2000, h: 1336 },
    { key: "pass", cat: "match", caption: "Switching play for Northumbria", w: 2000, h: 1333 },
    { key: "strike", cat: "match", caption: "Striking from distance", w: 2000, h: 1333 },
    { key: "carry", cat: "match", caption: "Carrying the ball past pressure", w: 2000, h: 1334 },
    { key: "scan", cat: "match", caption: "Scanning before receiving", w: 2000, h: 1333 },
    { key: "close", cat: "match", caption: "Close control in tight spaces", w: 2000, h: 1334 },
    { key: "run", cat: "match", caption: "Breaking forward with the ball", w: 2000, h: 1333 },
    { key: "shot", cat: "match", caption: "Arriving to shoot", w: 2000, h: 1335 },
    { key: "drive", cat: "match", caption: "Leading from midfield", w: 2000, h: 1333 },
    { key: "vision", cat: "match", caption: "Head up, picking the pass", w: 2000, h: 1333 },
    { key: "passing", cat: "match", caption: "Playing out from the middle", w: 2000, h: 1333 },
    { key: "press", cat: "match", caption: "Pressing to win it back", w: 2000, h: 1333 },
    { key: "touch", cat: "training", caption: "First touch in training", w: 2000, h: 1271 }
    // ADD: put name.webp and name_s.webp in assets/img/gallery, then { key: "name", cat: "match", caption: "Text", w: 2000, h: 1333 },
  ]
};
