import React, { useContext, useState } from 'react'
import { Button } from 'react-bootstrap';
import TextareaAutosize from 'react-textarea-autosize'
import { ModalContext } from '../../../context/ModalContext'
import { useNavigate } from 'react-router-dom'
import moment from 'moment'
import { app } from '../../../initFirebase'
import { getFirestore, addDoc, collection } from 'firebase/firestore';

const CommentRegister = ({postId}) => {
    const navi = useNavigate();
    const email = sessionStorage.getItem('email');
    const [content, setContent] = useState('리액트(React)는 페이스북(현 메타)에서 개발한 사용자 인터페이스(UI) 구축을 위한 자바스크립트 라이브러리입니다.');
    const db = getFirestore(app);

    const onRegister = async () => {
        if(content === '') {
            alert('Please enter content');
        } else {
            const data = {
                email, content, postId,
                date:moment(new Date()).format('YYYY-MM-DD HH:mm:ss')
            }
            await addDoc(collection(db, 'comments'), data);
            alert('success!');
            setContent('');
        }
    }
    return (
        <div className='my-5'>
        {email ?
            <div>
                <TextareaAutosize onChange={(e)=>setContent(e.target.value)}
                    value={content} placeholder='댓글 내용을 입력하세요.' className='textarea' minRows={5}/>
                <Button onClick={onRegister} className='px-5'>등록</Button>
            </div>
            :
            <div>
                <Button onClick={()=>navi('/login')} className='w-100' variant='outline-primary'>댓글쓰기(로그인)</Button>
            </div>
        }
        </div>
    )
}
export default CommentRegister