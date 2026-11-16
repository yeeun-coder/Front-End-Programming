// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAnalytics } from "firebase/analytics";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: process.env.REACT_APP_FIREBASEKEY,
  authDomain: "inhatc-8b397.firebaseapp.com",
  databaseURL: "https://inhatc-8b397-default-rtdb.asia-southeast1.firebasedatabase.app",
  projectId: "inhatc-8b397",
  storageBucket: "inhatc-8b397.firebasestorage.app",
  messagingSenderId: "412719893157",
  appId: "1:412719893157:web:3692d466c8f2ed66bd5b4c",
  measurementId: "G-RSJY5NSBBC"
};

// Initialize Firebase
export const app = initializeApp(firebaseConfig);
// const analytics = getAnalytics(app);