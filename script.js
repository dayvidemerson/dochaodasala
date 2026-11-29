const lightbox = document.querySelector('.lightbox')

if (typeof lightbox?.showModal === 'function') {
  const title = lightbox.querySelector('h2')
  const image = lightbox.querySelector('img')
  const close = lightbox.querySelector('button')
  let opener

  document.querySelectorAll('.preview-card').forEach((card) => {
    card.addEventListener('click', (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
      event.preventDefault()
      opener = card
      title.textContent = card.querySelector('.preview-caption').firstChild.textContent.trim()
      image.alt = card.querySelector('img').alt
      image.src = card.href
      lightbox.showModal()
    })
  })

  close.addEventListener('click', () => lightbox.close())
  lightbox.addEventListener('click', (event) => {
    if (event.target === lightbox) lightbox.close()
  })
  lightbox.addEventListener('close', () => opener?.focus())
}
