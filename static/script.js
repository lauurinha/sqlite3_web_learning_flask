async function sendData() {
    const name = document.getElementById('name').value
    const email = document.getElementById('email').value

    if(!name || !email) return alert("Fill everything out!")

    const response = await fetch ('/signup', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ name: name, email: email})
    })

    const result = await response.json()
    alert(result.message)

    if (response.ok){
        document.getElementById('name').value = ''
        document.getElementById('email').value = ''
        fetchUsers()
    }
}

async function fetchUsers() {
    const response = await fetch('/users')
    const list = await response.json()

    const ul = document.getElementById('users-list')
    ul.innerHTML = ''

    list.forEach(user => {
        const li = document.createElement('li')
        li.innerHTML = `<span>${user.name}</span> <small>${user.email}</small>`
        ul.appendChild(li)
    })
}

fetchUsers()
