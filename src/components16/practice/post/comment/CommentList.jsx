import React, { useContext, useEffect, useReducer, useState } from 'react'
import { app } from '../../../initFirebase'
import { getFirestore, collection, query, orderBy, where, onSnapshot, deleteDoc, doc, setDoc } from 'firebase/firestore'
import { Row, Col, Button} from 'react-bootstrap'
import TextareaAutosize from 'react-textarea-autosize'
import { ModalContext } from '../../../context/ModalContext'

const reducer = (comments, action) => {
    switch(action.type){
        case 'call':
            return action.rows.map(row=> row && {...row, isEdit:false});
        case 'ellipsis':
        case 'edit':
            return comments.map(c=>c.id===action.com.id ? {...c, isEdit:true} : c);
        case 'change':
            return comments.map(c=>c.id===action.com.id ? {...c, content:action.value} : c);
        case 'cancel':
            return comments.map(c=>c.id===action.com.id ? {...c, content:c.text, isEdit:false} : c);
        default:
            return comments;
    }
}

const CommentList = ({postId}) => {
    const [loading, setLoading] = useState(false);
    const { setConfirm } = useContext(ModalContext);
    const [comments, dispatch] = useReducer(reducer, []);
    const db = getFirestore(app);

    const getData = () => {
        const q=query(collection(db, 'comments'), 
        where('postId', '==', postId), orderBy('date', 'desc'));
        onSnapshot(q, result=>{
            const rows = [];
            result.docs.forEach(row=>{
                rows.push({id:row.id, ...row.data()});
            });
            console.log(rows);
            dispatch({type:'call', rows});
        });
    }

    useEffect(()=>{
        getData();
    }, []);

    const onDelete = async(id) => {
        if(window.confirm('Do you want to delete?')) {
            await deleteDoc(doc(db, 'comments', id));
            alert('success!');
        }
    }

    const onSave = async(comment) => {
        if(window.confirm('Do you want to update?')) {
            await setDoc(doc(db, 'comments', comment.id), comment);
        }
    }

    return (
        <div>
            {comments.map(com=>
                <div className='comment' key={com.id}>
                    <Row>
                        <Col>{com.email} | {com.date}</Col>
                        {!com.isEdit && com.email===sessionStorage.getItem('email') &&
                        <Col className='text-end'>
                            <Button onClick={()=>dispatch({type:'edit', com})} variant='link'>수정</Button>
                            <Button onClick={()=>onDelete(com.id)} variant='link'>삭제</Button>
                        </Col>
                        }
                    </Row>
                    {!com.isEdit ?
                    <div style={{whiteSpace:'pre-wrap'}}>{com.content}</div>
                    :
                    <div>
                        <TextareaAutosize onChange={(e)=>dispatch({type:'change', value:e.target.value, com})}
                            value={com.content} className='textarea'></TextareaAutosize>
                        <div className='text-end'>
                            <Button onClick={()=>onSave(com)} size='sm' className='me-2'>저장</Button>
                            <Button onClick={()=>dispatch({type:'cancel', com})} size='sm' variant='secondary'>취소</Button>
                        </div>
                    </div>
                    }
                </div>
            )}
        </div>
    )
}
export default CommentList