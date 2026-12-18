const { useState } = React;

function App() {

    // Navigation state
    const [activePage, setActivePage] = useState("Dashboard");
    const [menuOpen, setMenuOpen] = useState(false);

    // Student registration state
    const [students, setStudents] = useState([
        {
            id: 1,
            name: "John Smith",
            email: "john@gmail.com",
            className: "SS2",
            gender: "Male"
        },
        {
            id: 2,
            name: "Mary Johnson",
            email: "mary@gmail.com",
            className: "SS1",
            gender: "Female"
        },
        {
            id: 3,
            name: "David Brown",
            email: "david@gmail.com",
            className: "JSS3",
            gender: "Male"
        },
        {
            id: 4,
            name: "Sarah Williams",
            email: "sarah@gmail.com",
            className: "SS2",
            gender: "Female"
        }
    ]);

    const [search, setSearch] = useState("");
    const [showModal, setShowModal] = useState(false);

    const [newStudent, setNewStudent] = useState({
        name: "",
        email: "",
        className: "JSS1",
        gender: "Male"
    });

    // Add a new student
    function handleAddStudent(e) {
        e.preventDefault();

        const student = {
            ...newStudent,
            id: Date.now()
        };

        setStudents([...students, student]);

        setNewStudent({
            name: "",
            email: "",
            className: "JSS1",
            gender: "Male"
        });

        setShowModal(false);
    }

    // Search students
    const filteredStudents = students.filter(student =>
        student.name.toLowerCase().includes(search.toLowerCase()) ||
        student.email.toLowerCase().includes(search.toLowerCase()) ||
        student.className.toLowerCase().includes(search.toLowerCase())
    );

    // Navigation links
    const navigation = [
        "Dashboard",
        "Students",
        "Teachers",
        "Classes",
        "Attendance",
        "Payments"
    ];

    // Dashboard page
    function Dashboard() {
        return (
            <>
                <div className="stats">

                    <div className="card">
                        <h3>Total Students</h3>
                        <h2>{students.length + 1246}</h2>
                        <p>Student records</p>
                    </div>

                    <div className="card">
                        <h3>Total Teachers</h3>
                        <h2>86</h2>
                        <p>Teaching staff</p>
                    </div>

                    <div className="card">
                        <h3>Total Classes</h3>
                        <h2>32</h2>
                        <p>Available classes</p>
                    </div>

                    <div className="card">
                        <h3>Attendance</h3>
                        <h2>94%</h2>
                        <p>Today's attendance</p>
                    </div>

                </div>

                <StudentTable />
            </>
        );
    }

    // Student table
    function StudentTable() {
        return (
            <div className="section">

                <div className="section-header">
                    <h2>Recent Students</h2>

                    <div className="actions">

                        <input
                            className="search"
                            type="text"
                            placeholder="Search students..."
                            value={search}
                            onChange={(e) =>
                                setSearch(e.target.value)
                            }
                        />

                        <button
                            className="add-btn"
                            onClick={() => setShowModal(true)}
                        >
                            + Add Student
                        </button>

                    </div>
                </div>
                <div className="table-wrapper">
                    <table>
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Student Name</th>
                                <th>Email</th>
                                <th>Class</th>
                                <th>Gender</th>
                                <th>Status</th>
                            </tr>
                        </thead>

                        <tbody>
                            {filteredStudents.length > 0 ? (

                                filteredStudents.map(student => (

                                    <tr key={student.id}>
                                        <td>{student.id}</td>
                                        <td>{student.name}</td>
                                        <td>{student.email}</td>
                                        <td>{student.className}</td>
                                        <td>{student.gender}</td>
                                        <td>
                                            <span className="status">
                                                Active
                                            </span>
                                        </td>
                                    </tr>

                                ))

                            ) : (

                                <tr>
                                    <td colSpan="6">
                                        No students found.
                                    </td>
                                </tr>

                            )}
                        </tbody>
                    </table>
                </div>

            </div>
        );
    }

    // Other management pages
    function OtherPage({ page }) {

        const descriptions = {
            Teachers: "Manage teacher profiles, staff information and assignments.",
            Classes: "Create classes, assign teachers and organize students.",
            Attendance: "Monitor daily student attendance and attendance records.",
            Payments: "Manage school fees, payment records and outstanding balances."
        };

        return (
            <div className="page-content">
                <h2>{page} Management</h2>
                <p>{descriptions[page]}</p>
                <p>
                    This section is ready for additional {page.toLowerCase()} functionality.
                </p>
            </div>
        );
    }

    return (

        <div className="container">

            {/* SIDEBAR */}

            <aside className={`sidebar ${menuOpen ? "open" : ""}`}>

                <div className="logo">
                    🎓 EduManage
                </div>

                <h4>MAIN MENU</h4>

                {navigation.map(item => (

                    <button
                        key={item}
                        className={activePage === item ? "active" : ""}
                        onClick={() => {
                            setActivePage(item);
                            setMenuOpen(false);
                        }}
                    >
                        {item === "Dashboard" && "📊 "}
                        {item === "Students" && "👨‍🎓 "}
                        {item === "Teachers" && "👨‍🏫 "}
                        {item === "Classes" && "🏫 "}
                        {item === "Attendance" && "📅 "}
                        {item === "Payments" && "💳 "}

                        {item}
                    </button>

                ))}

            </aside>

            {/* MAIN CONTENT */}

            <main className="main">

                <header className="header">

                    <div>
                        <button
                            className="menu-btn"
                            onClick={() => setMenuOpen(!menuOpen)}
                        >
                            ☰ Menu
                        </button>
                        <h1>{activePage}</h1>

                        <p>
                            Welcome to your school administration dashboard.
                        </p>
                    </div>

                    <div className="admin">
                        👤 School Administrator
                    </div>

                </header>

                {/* PAGE DISPLAY */}

                {activePage === "Dashboard" && <Dashboard />}

                {activePage === "Students" && <StudentTable />}

                {activePage !== "Dashboard" &&
                 activePage !== "Students" && (
                    <OtherPage page={activePage} />
                )}

            </main>

            {/* ADD STUDENT MODAL */}

            {showModal && (

                <div className="modal-backdrop">

                    <div className="modal">

                        <h2>Register New Student</h2>

                        <form onSubmit={handleAddStudent}>

                            <input
                                type="text"
                                placeholder="Student Full Name"
                                value={newStudent.name}
                                onChange={(e) =>
                                    setNewStudent({
                                        ...newStudent,
                                        name: e.target.value
                                    })
                                }
                                required
                            />

                            <input
                                type="email"
                                placeholder="Student Email"
                                value={newStudent.email}
                                onChange={(e) =>
                                    setNewStudent({
                                        ...newStudent,
                                        email: e.target.value
                                    })
                                }
                                required
                            />

                            <select
                                value={newStudent.className}
                                onChange={(e) =>
                                    setNewStudent({
                                        ...newStudent,
                                        className: e.target.value
                                    })
                                }
                            >
                                <option value="JSS1">JSS1</option>
                                <option value="JSS2">JSS2</option>
                                <option value="JSS3">JSS3</option>
                                <option value="SS1">SS1</option>
                                <option value="SS2">SS2</option>
                                <option value="SS3">SS3</option>
                            </select>

                            <select
                                value={newStudent.gender}
                                onChange={(e) =>
                                    setNewStudent({
                                        ...newStudent,
                                        gender: e.target.value
                                    })
                                }
                            >
                                <option value="Male">Male</option>
                                <option value="Female">Female</option>
                            </select>

                            <div className="modal-actions">

                                <button
                                    type="button"
                                    className="cancel-btn"
                                    onClick={() => setShowModal(false)}
                                >
                                    Cancel
                                </button>
                                <button
                                    type="submit"
                                    className="add-btn"
                                >
                                    Register Student
                                </button>

                            </div>

                        </form>

                    </div>

                </div>

            )}

        </div>

    );
}

ReactDOM.createRoot(
    document.getElementById("root")
).render(<App />);