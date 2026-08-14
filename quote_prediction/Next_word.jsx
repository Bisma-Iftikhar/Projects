import React, { useState ,useEffect} from 'react'
import axios from "axios"
const Next_word = () => {
    const [sen, setSen] = useState("")
    const [predict, setPredict] = useState("")
    const [show, setShow] = useState(false)
    const [error, setError] = useState("")
    const calling=async()=>{
        if (sen.trim()===""){setShow(false)
            return setError("Please Enter a word")}
        setError("")
        const res=await axios.post("http://127set.0.0.1:8000/predict",{"data":sen})
        setShow(true)
        setPredict(res.data.text)  
        console.log("Hi g");
          
    }
  return (
    
    <div className='relative  flex flex-col gap-2 top-1/2   text-white'>
        <h1>🧠Next Word Prediction(LSTM)</h1>
    <div className='ml-16 mt-5 flex flex-col gap-3'>
        <p>Enter a sentence and a model will predict next word</p>
        <div className='ml-4 flex flex-col gap-5 justify-center items-center w-full'>
            <input value={sen} className="bg-red-950 p-2 w-full ml-5 rounded-sm  hover:border-2 hover:border-red-700 "type="text" onChange={(e)=>setSen(e.target.value)} placeholder='Type a sentence here...'/>
            <button onClick={calling} className='border-2 w-[190px] active:scale-95 duration-75 transition-all   border-gray-800 bg-neutral-900 rounded-sm p-1'>Predict Next Word</button>
           {show&& <button className='bg-green-800 rounded-sm  text-green-300 p-2'>Predicted Next Word: {predict}</button>}
           {error && <button className='bg-red-800 text-red-300 p-2 rounded-sm '>{error}</button>}
    </div>
    </div>
    </div>
  )
}

export default Next_word