# 기말 빈칸 문제 생성기: 폴더의 실제 코드에서 ⟦정답⟧ 부분만 빈칸으로 바꾼다 (코드는 절대 수정하지 않음).
# 실행: python3 make_quiz.py  →  "기말 문제.md", "기말_퀴즈.html" 생성
import json, html, pathlib, re

SRC = pathlib.Path(__file__).resolve().parent.parent / 'react_c/react-project/src'
OUT = pathlib.Path(__file__).resolve().parent

# (강, 파일경로, {세트이름: [(줄번호, '문맥 ⟦정답⟧ 문맥'), ...]})
# 문맥은 그 줄에 정확히 한 번만 있어야 한다 (아니면 에러).
A, B = 'A 훅·라우터·함수 이름', 'B 로직·값·식'
SPEC = [
 ('7강', 'components07/done/AboutPage.jsx', {
   'A': [(5, '= ⟦useSearchParams⟧()'), (6, '⟦parseInt⟧(search'), (6, "search.⟦get⟧('page')"), (8, "search.get('⟦detail⟧')")],
   'B': [(8, "⟦===⟧'true'"), (8, "==='⟦true⟧'"), (13, '{detail ⟦&&⟧'), (14, '{⟦page+1⟧}'), (14, '검색어:{⟦query⟧}')]}),
 ('7강', 'components07/done/JSONPage.jsx', {
   'A': [(7, '⟦useState⟧(null)'), (9, '= ⟦useParams⟧()'), (10, '= ⟦useSearchParams⟧()'), (13, '= ⟦useNavigate⟧()'),
         (17, 'response.⟦json⟧()'), (20, '⟦setResponse⟧(json)'), (24, '⟦useEffect⟧(() =>'), (32, 'JSON.⟦stringify⟧(response')],
   'B': [(9, '{ ⟦type⟧ }'), (11, '⟦parseInt⟧(search'), (11, "|| ⟦1⟧;"), (16, '/${⟦type⟧}?id=${⟦id⟧}'), (26, '}, [⟦type, id⟧]'),
         (32, '{response ⟦&&⟧ JSON'), (34, '?id=${⟦id-1⟧}'), (34, 'disabled={⟦id===1⟧}')]}),
 ('7강', 'components07/done/JSONRouter.jsx', {
   'A': [(11, "<⟦NavLink⟧ to='/json/posts'>"), (15, '<⟦Routes⟧>'), (16, "<⟦Route⟧ path="), (16, "path='/json/⟦:type⟧'"), (16, 'element={<⟦JSONPage⟧/>}')]}),
 ('7강', 'components07/done/MainRouter.jsx', {
   'A': [(16, '{ ⟦pathname⟧ } = ⟦useLocation⟧()'), (21, "<li><⟦NavLink⟧ to='/'>"), (27, '<⟦Routes⟧>'), (28, "<⟦Route⟧ path='/'"),
         (28, "element={<⟦HomePage⟧/>}")],
   'B': [(19, '({⟦pathname⟧})'), (22, "page=1⟦&⟧query"), (22, "/about⟦?⟧page"), (29, "path='⟦/about⟧'"), (30, "path='/profiles/⟦*⟧'"),
         (31, "path='/info' element={<⟦AboutPage⟧/>}")]}),
 ('7강', 'components07/done/NaviPage.jsx', {
   'A': [(5, 'navi=⟦useNavigate⟧()'), (9, 'navi(⟦-1⟧)'), (10, "navi('⟦/⟧')")]}),
 ('7강', 'components07/done/Profile.jsx', {
   'A': [(10, '{⟦username⟧} = ⟦useParams⟧()'), (11, 'data[⟦username⟧]'), (15, 'profile.⟦name⟧'), (16, 'profile.⟦description⟧')]}),
 ('7강', 'components07/done/ProfilePage.jsx', {
   'A': [(10, "<⟦NavLink⟧ to='/profiles/hong'>"), (14, '<⟦Routes⟧>'), (15, "<⟦Route⟧ path='/'"), (16, "path='/⟦:username⟧'"), (16, 'element={<⟦Profile⟧/>}')]}),

 ('8강', 'components08/done/FormPage.jsx', {
   'A': [(16, '⟦useState⟧(initForm)'), (18, '⟦useRef⟧(initForm)'), (19, '= ⟦useContext⟧(ModalContext)'), (22, 'e.⟦preventDefault⟧()'),
         (42, 'setForm(formRef.⟦current⟧)'), (49, '[e.target.⟦name⟧]:e.target.⟦value⟧'), (57, '<Form ⟦onSubmit⟧={onSubmit} ⟦onReset⟧={onReset}>'),
         (59, '<InputGroup.⟦Text⟧>아이디')],
   'B': [(17, '} = ⟦form⟧;'), (19, '{ ⟦setAlert⟧, ⟦setConfirm⟧ }'), (23, "if(id===⟦''⟧)"), (29, '⟦action⟧:()=>{'), (49, 'setForm({⟦...form⟧,'),
         (74, "as='⟦textarea⟧'"), (76, 'disabled={JSON.⟦stringify⟧(form)'), (77, "type='⟦submit⟧'"), (79, "type='⟦reset⟧'")]}),
 ('8강', 'components08/done/LayoutPage.jsx', {
   'A': [(10, '= ⟦useState⟧([])'), (12, 'lastRef = ⟦useRef⟧(1)'), (17, 'await axios.⟦get⟧(url)'), (25, '⟦useEffect⟧(()=>{'), (33, '{posts.⟦map⟧(post=>'),
         (36, '<Card.⟦Body⟧>'), (39, '<Card.⟦Footer⟧>'), (46, 'last={lastRef.⟦current⟧}')],
   'B': [(15, '⟦async⟧()'), (17, '⟦await⟧ axios'), (18, '(page-1) * ⟦size⟧ + 1'), (19, 'page ⟦*⟧ size'),
         (20, 'res.data.⟦filter⟧(post=>post.id⟦>=⟧start && post.id⟦<=⟧end)'), (22, 'Math.⟦ceil⟧(res.data.⟦length⟧/size)'), (27, '}, [⟦page⟧]);'),
         (34, 'key={post.⟦id⟧}')]}),
 ('8강', 'components08/done/TablePage.jsx', {
   'A': [(12, 'size=⟦10⟧'), (14, '⟦async⟧()'), (16, 'axios.⟦get⟧(url)'), (17, 'const start = (page⟦-1⟧) * size ⟦+ 1⟧'), (19, 'res.data.⟦filter⟧'),
         (21, 'Math.⟦ceil⟧(res.data.length⟦/⟧size)'), (31, '<⟦Table⟧ hover'), (41, '<⟦PageButton⟧ page={page} ⟦setPage⟧={setPage}')]}),
 ('8강', 'components08/done/PageButton.jsx', {
   'A': [(4, '({ ⟦page⟧, ⟦setPage⟧, ⟦last⟧ })'), (7, 'setPage(⟦page-1⟧)'), (7, 'disabled={⟦page===1⟧}'), (9, 'setPage(⟦page+1⟧)'), (9, 'disabled={page===⟦last⟧}')]}),
 ('8강', 'components08/done/MainRouter.jsx', {
   'A': [(13, '<⟦ModalProvider⟧>'), (14, '<⟦Container⟧ className'), (19, '<⟦Routes⟧>'), (21, "path='⟦/table⟧'"), (22, "element={<⟦FormPage⟧/>}")]}),
 ('8강', 'components08/context/ModalContext.js', {
   'A': [(3, 'export const ModalContext = ⟦createContext⟧(null)')]}),
 ('8강', 'components08/context/ModalProvider.jsx', {
   'A': [(6, '({⟦children⟧})'), (7, '[mAlert, setAlert] = ⟦useState⟧({'), (15, '⟦action⟧:()=>{}'), (19, '<ModalContext.⟦Provider⟧ value='),
         (19, 'value={{⟦mAlert⟧, setAlert, mConfirm, ⟦setConfirm⟧}}'), (20, '{⟦children⟧}'), (21, '<⟦AlertModal⟧/>')]}),
 ('8강', 'components08/context/AlertModal.jsx', {
   'A': [(9, '= ⟦useContext⟧(ModalContext)'), (10, '⟦useRef⟧(null)'), (13, '⟦...mAlert⟧,'), (14, 'show:⟦false⟧'), (18, 'closeRef.current.⟦focus⟧()'),
         (22, 'show={mAlert.⟦show⟧} onHide={⟦handleClose⟧}'), (29, '{mAlert.⟦message⟧}'), (31, 'ref={⟦closeRef⟧}')]}),
 ('8강', 'components08/context/ConfirmModal.jsx', {
   'A': [(9, '{ mConfirm, setConfirm } = ⟦useContext⟧(ModalContext)'), (12, 'setConfirm({ show:⟦false⟧ })'), (14, 'mConfirm.⟦action⟧()'), (15, '⟦handleClose⟧();'),
         (24, 'backdrop="⟦static⟧"'), (31, '{mConfirm.⟦message⟧}'), (34, 'onClick={⟦handlePrimary⟧}')]}),

 ('9강', 'components09/done/BookPage.jsx', {
   'A': [(14, '⟦useState⟧(false)'), (18, '= ⟦useSearchParams⟧()'), (20, "search.⟦get⟧('query')"), (22, '= ⟦useNavigate⟧()'), (31, 'await ⟦axios⟧(url, config)'),
         (37, '⟦useEffect⟧(()=>{'), (63, '<⟦SearchForm⟧ query={query}/>'), (83, '<⟦PagingButton⟧ page')],
   'B': [(20, "|| '⟦리액트⟧'"), (21, '⟦parseInt⟧(search'), (28, "'Authorization':`⟦KakaoAK⟧ ${process.env.⟦REACT_APP_KAKAOAK⟧}`"), (29, 'params:{⟦size, query, page⟧}'),
         (39, '}, [⟦page, query⟧]'), (46, 'if(⟦loading⟧ || ⟦!response⟧)'), (47, '{ ⟦documents⟧, ⟦meta⟧ }'), (48, 'Math.ceil(meta.⟦pageable_count⟧/12)'),
         (83, '{last ⟦>=⟧2 &&'), (84, 'documents.⟦length⟧ === 0')]}),
 ('9강', 'components09/common/PagingButton.jsx', {
   'A': [(4, '({⟦page⟧, ⟦last⟧, ⟦query⟧})'), (5, '= ⟦useNavigate⟧()'), (6, '{ ⟦pathname⟧ } = ⟦useLocation⟧()'), (10, 'navi(`${⟦pathname⟧}?page=${⟦page-1⟧}&query=${query}`)'),
         (14, 'disabled={page===⟦last⟧}')]}),
 ('9강', 'components09/common/SearchForm.jsx', {
   'A': [(7, '= ⟦useLocation⟧()'), (9, '= ⟦useRef⟧(null)'), (10, '= useState(⟦query⟧)'), (14, 'navi(`${pathname}?⟦query⟧=${⟦text⟧}`)'), (18, 'textRef.current.⟦focus⟧()'),
         (19, '}, ⟦[]⟧);'), (26, 'ref={⟦textRef⟧}'), (26, 'setText(e.⟦target⟧.⟦value⟧)')]}),
 ('9강', 'components09/done/MenuBar.jsx', {
   'A': [(8, '<⟦Navbar⟧ expand="lg"'), (12, '<Navbar.⟦Collapse⟧ id='), (14, '<Nav.⟦Link⟧ href="/book">'), (14, 'href="⟦/book⟧">도서검색')]}),

 ('11강', 'components11/done/BookPage.jsx', {
   'A': [(30, 'await ⟦axios⟧(url, config)'), (38, '}, [⟦query, page⟧]'), (42, 'const {documents, meta} = ⟦response⟧'), (43, 'Math.⟦ceil⟧(meta.pageable_count/⟦size⟧)'),
         (50, '{documents.⟦map⟧((book, ⟦index⟧)=>'), (54, '<⟦BookModal⟧ book={⟦book⟧}/>'), (58, '{(page-1) * ⟦size⟧ + ⟦index⟧ + 1}.'), (67, '{last ⟦>⟧ 1 &&')]}),
 ('11강', 'components16/done/ShopPage.jsx', {
   'A': [(26, "const url = '⟦/search/shop.json⟧'"), (29, "'⟦X-Naver-Client-Id⟧':process.env.REACT_APP_NAVERID"), (30, "process.env.⟦REACT_APP_NAVERSECRET⟧"),
         (32, 'params:{start:⟦(page-1)*size+1⟧, query:query, ⟦display⟧:size}'), (45, 'const { ⟦total⟧, ⟦items⟧ } = response'), (46, 'Math.ceil(⟦total⟧/size)')],
   'B': [(21, "|| '⟦노트북⟧'"), (44, 'if(loading || ⟦!response⟧)'), (53, '{ items.⟦map⟧(shop=>'), (54, 'key={shop.⟦productId⟧}'), (57, '<⟦Cart⟧ shop={shop}/>'),
         (58, '<⟦ShopModal⟧ shop={shop}/>'), (61, '⟦dangerouslySetInnerHTML⟧={{⟦__html⟧:shop.title}}'), (67, 'items.⟦length⟧===0')]}),
 ('11강', 'components16/done/book/BookModal.jsx', {
   'A': [(12, '[show, setShow] = ⟦useState⟧(false)'), (13, '() => setShow(⟦false⟧)'), (14, '() => setShow(⟦true⟧)'), (18, 'onClick={⟦handleShow⟧}'),
         (20, 'show={⟦show⟧} onHide={⟦handleClose⟧}'), (33, 'parseInt(book.price).⟦toLocaleString⟧()'), (36, 'book.datetime.⟦substr⟧(0, 10)'),
         (41, "{book.contents ⟦||⟧ '내용없음'}")]}),
 ('11강', 'components16/done/shop/ShopModal.jsx', {
   'A': [(11, '⟦useState⟧(false)'), (16, 'src={shop.⟦image⟧}'), (17, 'onHide={⟦handleClose⟧}'), (27, '⟦dangerouslySetInnerHTML⟧={{__html:shop.title}}'),
         (29, "{shop.lprice ⟦?⟧ parseInt(shop.lprice).toLocaleString()⟦:⟧ '미정'}"), (32, '{shop.⟦mallName⟧}'), (33, '{shop.⟦category1⟧}')]}),
 ('11강', 'components16/initFirebase.js', {
   'A': [(10, 'apiKey: process.env.⟦REACT_APP_FIREBASEKEY⟧'), (21, 'export const ⟦app⟧ = ⟦initializeApp⟧(firebaseConfig)')]}),
 ('11강', 'components16/done/user/LoginPage.jsx', {
   'A': [(13, '= ⟦useContext⟧(ModalContext)'), (15, 'const auth = ⟦getAuth⟧(⟦app⟧)'), (34, '⟦signInWithEmailAndPassword⟧(auth, email, pass)'),
         (34, '.⟦then⟧(success=>'), (38, '}).⟦catch⟧(error=>'), (59, '<⟦Link⟧ to =')],
   'B': [(23, '[e.target.⟦name⟧]:e.target.value'), (28, "if(⟦!⟧email.⟦includes⟧('@'))"), (30, 'pass.⟦length⟧ < ⟦8⟧'), (35, "sessionStorage.⟦setItem⟧('email', email)"),
         (36, "sessionStorage.setItem('uid', success.⟦user⟧.⟦uid⟧)"), (37, 'navi(⟦-1⟧)'), (39, 'message:error.⟦message⟧'), (59, "to ='⟦/join⟧'")]}),
 ('11강', 'components16/done/user/JoinPage.jsx', {
   'A': [(13, '⟦getAuth⟧(app)'), (21, 'setForm({...form, [e.target.name]:e.target.⟦value⟧})'), (26, "email.⟦includes⟧('@')"),
         (31, '⟦createUserWithEmailAndPassword⟧(auth, email, pass)'), (32, "navi('⟦/⟧')"), (34, 'setAlert({show:⟦true⟧, message:error.message})')]}),
 ('11강', 'components16/done/MenuBar.jsx', {
   'A': [(13, '{ setConfirm } = ⟦useContext⟧(ModalContext)'), (15, "sessionStorage.⟦getItem⟧('email')"), (16, '{pathname} = ⟦useLocation⟧()'),
         (23, 'sessionStorage.⟦clear⟧()'), (36, "className={pathname==='/book' ⟦&&⟧ 'active'}"), (39, '{⟦email⟧ &&'), (47, '{email ⟦?⟧'),
         (50, 'onClick={⟦onLogout⟧}')]}),

 ('12강', 'components16/done/BookPage.jsx', {
   'A': [(54, "<Card.Body className='⟦position-relative⟧'>"), (55, '<⟦Favorite⟧ book={book}/>'), (56, '<⟦BookModal⟧ book={book}/>'),
         (60, '{(page-1) * size + index ⟦+ 1⟧}.'), (69, '<PagingButton page={page} last={⟦last⟧} query={⟦query⟧}/>')]}),
 ('12강', 'components16/done/book/Favorite.jsx', {
   'A': [(16, 'const db = ⟦getDatabase⟧(app)'), (17, "sessionStorage.getItem('⟦uid⟧')"), (20, 'await ⟦set⟧(⟦ref⟧(db, `/favorite/${uid}/${book.isbn}`), book)'),
         (28, '⟦onValue⟧(ref(db,'), (29, 'snapshop.⟦exists⟧()'), (38, 'await ⟦remove⟧(ref(db,'), (45, '<⟦FaHeart⟧ onClick={onRemove}/>'),
         (47, '<⟦FaRegHeart⟧ onClick={onRegister}/>')],
   'B': [(18, '⟦async⟧()=>'), (19, 'if(⟦uid⟧)'), (20, '`/favorite/${⟦uid⟧}/${book.⟦isbn⟧}`'), (23, "navi('⟦/login⟧')"), (35, '}, ⟦[]⟧);'),
         (44, '{⟦isFavorite⟧ ?'), (45, 'onClick={⟦onRemove⟧}'), (47, 'onClick={⟦onRegister⟧}')]}),
 ('12강', 'components16/done/book/FavoritePage.jsx', {
   'A': [(14, '⟦getDatabase⟧(app)'), (19, '⟦onValue⟧(ref(db, `/favorite/${uid}`), snapshot=>'), (21, 'snapshot.⟦forEach⟧(row=>'),
         (22, 'rows.⟦push⟧({key:row.⟦key⟧, ...row.⟦val⟧()})'), (39, '⟦remove⟧(ref(db, `/favorite/${uid}/${book.⟦key⟧}`))'),
         (64, 'parseInt(book.⟦sale_price⟧).toLocaleString()'), (65, 'onClick={()=>⟦onRemove⟧(book)}')]}),

 ('14강', 'components16/done/shop/Cart.jsx', {
   'A': [(13, '⟦getFirestore⟧(app)'), (17, "q=⟦query⟧(⟦collection⟧(db,'cart'), ⟦where⟧('uid','==',uid)"), (18, 'await ⟦getCountFromServer⟧(q)'),
         (19, 'snapshot.⟦data⟧().⟦count⟧ > 0'), (22, "await ⟦addDoc⟧(collection(db, 'cart'), { uid, ⟦...shop⟧ })"), (32, '<⟦FaCartPlus⟧ onClick')],
   'B': [(17, "where('productId','⟦==⟧',shop.⟦productId⟧)"), (19, 'count ⟦>⟧ 0'), (22, "collection(db, '⟦cart⟧')"), (26, "navi('⟦/login⟧')")]}),
 ('14강', 'components16/done/shop/CartPage.jsx', {
   'A': [(14, '⟦getFirestore⟧(app)'), (19, "q=query(collection(db, 'cart'), ⟦where⟧('uid','==',⟦uid⟧))"), (20, '⟦onSnapshot⟧(q, snapshot=>'),
         (22, 'snapshot.⟦docs⟧.forEach(row=>'), (23, 'rows.push({id:row.⟦id⟧, ...row.⟦data⟧()})'), (40, "await ⟦deleteDoc⟧(⟦doc⟧(db, 'cart', id))"),
         (65, 'parseInt(product.⟦lprice⟧).toLocaleString()'), (67, 'onClick={()=>onRemove(product.⟦id⟧)}')]}),
 ('14강', 'components16/done/post/PostRouter.jsx', {
   'A': [(10, '<⟦Routes⟧>'), (11, "path='⟦/⟧' element={<ListPage/>}"), (12, "path='⟦/register⟧'"), (13, "path='/⟦:id⟧'"), (14, "path='/update/⟦:id⟧'"), (14, 'element={<⟦UpdatePage⟧/>}')]}),
 ('14강', 'components16/done/MainRouter.jsx', {
   'A': [(17, '<⟦ModalProvider⟧>'), (19, '<⟦MenuBar⟧/>'), (26, "path='⟦/favorite⟧'"), (27, "path='/cart' element={<⟦CartPage⟧/>}"), (28, "path='/post/⟦*⟧'"),
         (28, 'element={<⟦PostRouter⟧/>}')]}),
 ('14강', 'components16/done/post/RegisterPage.jsx', {
   'A': [(17, '{ setAlert, setConfirm } = ⟦useContext⟧(ModalContext)'), (23, 'setForm({⟦...form⟧, [e.target.name]:e.target.value})'), (26, 'db=⟦getFirestore⟧(app)'),
         (29, 'e.⟦preventDefault⟧()'), (33, "email:sessionStorage.⟦getItem⟧('email')"), (34, "date:⟦moment⟧(new ⟦Date⟧()).⟦format⟧('YYYY-MM-DD HH:mm:ss')"),
         (36, "await ⟦addDoc⟧(⟦collection⟧(db, 'posts'), data)")],
   'B': [(21, '{title, body} = ⟦form⟧'), (28, '⟦async⟧(e)'), (37, "navi('⟦/post⟧')"), (45, 'setForm(⟦initForm⟧)'), (55, '<Form onSubmit={onSubmit} ⟦onReset⟧={onReset}>'),
         (59, "as='⟦textarea⟧'"), (61, "disabled={title===⟦''⟧}"), (62, 'JSON.⟦stringify⟧(form)===JSON.stringify(⟦initForm⟧)')]}),
 ('14강', 'components16/done/post/ListPage.jsx', {
   'A': [(12, '⟦getFirestore⟧(app)'), (15, '[search] = ⟦useSearchParams⟧()'), (20, "!sessionStorage.⟦getItem⟧('email')"), (28, "q=⟦query⟧(collection(db, 'posts'), ⟦orderBy⟧('date', '⟦desc⟧'))"),
         (29, '⟦onSnapshot⟧(q, snapshot=>'), (31, 'snapshot.⟦docs⟧.⟦forEach⟧((row,index)=>'), (32, 'rows.push({index, id:row.id, ⟦...row.data()⟧})'),
         (69, '<⟦Link⟧ to={`/post/${post.id}`}>')],
   'B': [(17, 'size = ⟦5⟧'), (23, "navi('⟦/post/register⟧')"), (35, 'const start = (page-1) ⟦*⟧ size'), (36, 'const end = page * size ⟦-1⟧'),
         (37, 'rows.⟦filter⟧(row=>row.index⟦>=⟧start && row.index⟦<=⟧end)'), (38, 'setResponse({posts:⟦data⟧, total:rows.⟦length⟧})'), (44, '}, [⟦page⟧]);'),
         (48, 'Math.ceil(⟦total⟧/size)'), (68, '{post.⟦index+1⟧}'), (69, 'to={`/post/${post.⟦id⟧}`}')]}),

 ('15강', 'components16/done/post/ReadPage.jsx', {
   'A': [(17, '{ setConfirm } = ⟦useContext⟧(ModalContext)'), (20, '{id} = ⟦useParams⟧()'), (25, "await ⟦getDoc⟧(⟦doc⟧(db, 'posts', id))"), (27, 'setPost(snapshot.⟦data⟧())'),
         (39, "await ⟦deleteDoc⟧(doc(db, 'posts', id))"), (40, 'navi(⟦-1⟧)'), (53, 'navi(`/post/⟦update⟧/${id}`)')],
   'B': [(22, "useState(⟦''⟧)"), (45, 'if(⟦!post⟧)'), (51, "post.email ⟦===⟧ sessionStorage.getItem('⟦email⟧')"), (61, "style={{⟦whiteSpace⟧:'⟦pre-wrap⟧'}}"),
         (61, '{post.⟦body⟧}'), (67, '<⟦CommentRegister⟧ postId={⟦id⟧}/>'), (68, '<⟦CommentList⟧ postId={id}/>')]}),
 ('15강', 'components16/done/post/UpdatePage.jsx', {
   'A': [(17, '{id} = ⟦useParams⟧()'), (20, 'formRef = ⟦useRef⟧(null)'), (28, "await ⟦getDoc⟧(doc(db, 'posts', id))"), (30, 'formRef.⟦current⟧ = snapshot.⟦data⟧()'),
         (44, "await ⟦setDoc⟧(doc(db, 'posts', id), ⟦form⟧)"), (56, 'setForm(formRef.⟦current⟧)')],
   'B': [(21, "useState(⟦''⟧)"), (22, '{title, body} = ⟦form⟧'), (36, '}, ⟦[]⟧);'), (45, 'navi(⟦-1⟧)'), (61, 'if(⟦!form⟧)'),
         (73, 'disabled={JSON.stringify(⟦form⟧)===JSON.stringify(⟦formRef.current⟧)}')]}),

 ('16강', 'components16/done/post/comment/CommentRegister.jsx', {
   'A': [(10, '({⟦postId⟧})'), (11, "sessionStorage.⟦getItem⟧('email')"), (15, '⟦getFirestore⟧(app)'),
         (17, "date:⟦moment⟧(new Date()).⟦format⟧('YYYY-MM-DD HH:mm:ss')"), (18, "await ⟦addDoc⟧(collection(db, '⟦comments⟧'), data)"),
         (26, '<⟦TextareaAutosize⟧ value={content}'), (27, 'minRows={⟦5⟧}')],
   'B': [(17, 'const data = {⟦postId⟧, content, email,'), (19, "setContent(⟦''⟧)"), (24, '{⟦email⟧ ?'), (28, "disabled={content===⟦''⟧}"), (32, "navi('⟦/login⟧')")]}),
 ('16강', 'components16/done/post/comment/CommentList.jsx', {
   'A': [(8, 'const reducer = (⟦comments⟧, ⟦action⟧) =>'), (9, 'switch(action.⟦type⟧)'), (11, 'action.⟦rows⟧.map(row=>row && {...row, isEllipsis:⟦true⟧, isEdit:⟦false⟧, text:row.⟦content⟧})'),
         (28, '[comments, ⟦dispatch⟧] = ⟦useReducer⟧(⟦reducer⟧, [])'), (32, "⟦where⟧('postId','==',postId), ⟦orderBy⟧('date','desc')"), (39, "dispatch({type:'⟦call⟧', rows})"),
         (52, "await ⟦deleteDoc⟧(doc(db, 'comments', id))"), (63, "await ⟦setDoc⟧(doc(db, 'comments', id), {postId, content, email, date})")],
   'B': [(13, 'c.id===action.id ⟦?⟧ {...c, isEllipsis:⟦!c.isEllipsis⟧}⟦:⟧ c'), (15, '{...c, isEdit:⟦true⟧}'), (17, '{...c, content:action.⟦value⟧}'),
         (19, '{...c, isEdit:false, content:c.⟦text⟧}'), (21, 'return ⟦comments⟧;'), (62, 'const {id, content, email, date} = ⟦comment⟧'),
         (73, '{⟦!comment.isEdit⟧ && comment.email===⟦email⟧ &&'), (75, "dispatch({type:'⟦edit⟧', id:comment.id})"),
         (80, "className={`content ${comment.⟦isEllipsis⟧ && '⟦text-truncate⟧'}`}"), (85, "dispatch({type:'⟦change⟧', id:comment.id, value:e.target.⟦value⟧})"),
         (88, "dispatch({type:'⟦cancel⟧', id:comment.id})")]}),
 ('16강', 'components16/common/PagingButton.jsx', {
   'A': [(5, '= ⟦useNavigate⟧()'), (6, '{ pathname } = ⟦useLocation⟧()'), (8, 'navi(`${⟦pathname⟧}?page=${⟦page⟧}&query=${query}`)'), (12, 'onChangePage(⟦page-1⟧)'),
         (14, 'disabled={page===⟦last⟧}')]}),
 ('16강', 'components16/common/SearchForm.jsx', {
   'A': [(9, '⟦useRef⟧(null)'), (13, 'e.⟦preventDefault⟧()'), (14, 'navi(`${pathname}?query=${⟦text⟧}&page=⟦1⟧`)'), (18, 'textRef.⟦current⟧.focus()'), (26, 'ref={⟦textRef⟧}')]}),
 ('16강', 'components16/common/PaginationButton.jsx', {
   'A': [(13, 'Math.⟦ceil⟧(page/displayPageNum) ⟦*⟧ displayPageNum'), (14, 'endPage - displayPageNum ⟦+ 1⟧'), (15, 'if(endPage ⟦>⟧ last) endPage=⟦last⟧'),
         (19, 'number ⟦<=⟧ endPage'), (20, 'items.⟦push⟧('), (21, '<Pagination.⟦Item⟧ key={number} active={number ⟦===⟧ active}'),
         (31, '<Pagination.⟦First⟧ onClick={()=>onChangePage(⟦1⟧)}'), (39, '<Pagination.⟦Last⟧ onClick={()=>onChangePage(⟦last⟧)}')]}),
 ('16강', 'components16/context/AlertModal.jsx', {
   'A': [(9, '⟦useContext⟧(ModalContext)'), (12, '⟦...mAlert⟧,'), (16, '⟦useEffect⟧(()=>{'), (17, 'if(closeRef.⟦current⟧) closeRef.current.⟦focus⟧()'), (18, '}, [⟦mAlert⟧]);'),
         (21, 'show={mAlert.⟦show⟧}'), (28, '{mAlert.⟦message⟧}')]}),
 ('16강', 'components16/context/ConfirmModal.jsx', {
   'A': [(11, 'setConfirm({ show:⟦false⟧ })'), (13, 'mConfirm.⟦action⟧()'), (14, '⟦handleClose⟧();'), (19, '}, [⟦mConfirm⟧]);'), (22, 'backdrop="⟦static⟧"'),
         (31, 'ref={⟦closeRef⟧}'), (32, 'onClick={⟦handlePrimary⟧}')]}),
]
SET_NAME = {'A': A, 'B': B}
CIRCLE = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳㉑㉒㉓㉔㉕'


def code_only(lines):
    # 주석은 시험에 안 나옴: 블록 주석 줄은 '', 줄 끝 // 주석은 잘라낸다 (http:// 는 제외)
    out, in_block = [], False
    for l in lines:
        s = l.lstrip()
        if in_block:
            in_block = '*/' not in l
            out.append('')
        elif s.startswith(('/*', '{/*', '//')):
            in_block = s.startswith(('/*', '{/*')) and '*/' not in l
            out.append('')
        else:
            c = re.search(r'(^|[^:])//', l)
            out.append(l if not c else l[:c.start() + 1])
    return out


def build():
    files = []
    for lec, path, sets in SPEC:
        lines = (SRC / path).read_text(encoding='utf-8').split('\n')
        code = code_only(lines)
        variants = []
        for key, blanks in sets.items():
            out = []
            for ln, ctx in blanks:
                plain = ctx.replace('⟦', '').replace('⟧', '')
                line = lines[ln - 1]
                assert line.count(plain) == 1, f'{path}:{ln} 문맥 "{plain}" 이 {line.count(plain)}번 있음 → {line!r}'
                assert not line.lstrip().startswith('import'), f'{path}:{ln} import 줄은 빈칸 금지'
                base = line.index(plain)
                pos, i = base, 0  # walk ctx, mapping ⟦..⟧ spans to columns in the real line
                for part in ctx.split('⟦'):
                    if i:
                        ans, rest = part.split('⟧')
                        out.append({'line': ln, 'start': pos, 'end': pos + len(ans), 'answer': ans})
                        pos += len(ans) + len(rest)
                    else:
                        pos += len(part)
                    i += 1
            out.sort(key=lambda b: (b['line'], b['start']))
            for a, b in zip(out, out[1:]):
                assert (a['line'], a['end']) <= (b['line'], b['start']), f'{path}:{a["line"]} 빈칸 겹침'
            for b in out:
                assert lines[b['line'] - 1][b['start']:b['end']] == b['answer']
                assert b['end'] <= len(code[b['line'] - 1]), f'{path}:{b["line"]} 주석 안에는 빈칸 금지'
            variants.append({'key': key, 'name': SET_NAME[key], 'blanks': out})
        files.append({'lec': lec, 'path': path, 'name': path.split('/')[-1], 'lines': lines, 'variants': variants})
    return files


def blanked(lines, blanks, mark):
    lines = list(lines)
    for n, b in reversed(list(enumerate(blanks))):
        l = lines[b['line'] - 1]
        lines[b['line'] - 1] = l[:b['start']] + mark(n) + l[b['end']:]
    return '\n'.join(lines)


def write_md(files):
    md = ['# 기말 빈칸 문제', '',
          '> `make_quiz.py`가 폴더의 **실제 done 코드**에서 정답 부분만 `( ① )`로 바꿔 만든 문제입니다. 코드는 한 글자도 바꾸지 않았습니다.',
          '> import 줄은 빈칸이 없으니 import를 보고 유추하세요. 직접 풀려면 `기말_퀴즈.html`을 브라우저로 여세요.',
          '> 세트 A = 훅·라우터·함수 이름 / 세트 B = 로직·값·식', '']
    lec = None
    for f in files:
        if f['lec'] != lec:
            lec = f['lec']
            md += [f'## {lec}', '']
        md += [f"### {f['name']}  ", f"`{f['path']}`", '']
        for v in f['variants']:
            bl = v['blanks']
            md += [f"#### 세트 {v['name']} ({len(bl)}문항)", '', '```jsx',
                   blanked(f['lines'], bl, lambda n: f'(  {CIRCLE[n]}  )'), '```', '',
                   '<details><summary>정답 보기</summary>', '',
                   '  '.join(f"{CIRCLE[n]} `{b['answer']}`" for n, b in enumerate(bl)), '', '</details>', '']
    (OUT / '기말 문제.md').write_text('\n'.join(md), encoding='utf-8')


def write_html(files):
    tpl = (OUT / 'quiz_template.html').read_text(encoding='utf-8')
    data = json.dumps(files, ensure_ascii=False).replace('</', '<\\/')
    (OUT / '기말_퀴즈.html').write_text(tpl.replace('/*DATA*/null', data), encoding='utf-8')


if __name__ == '__main__':
    files = build()
    write_md(files)
    write_html(files)
    print(len(files), '파일,', sum(len(b['blanks']) for f in files for b in f['variants']), '빈칸')
