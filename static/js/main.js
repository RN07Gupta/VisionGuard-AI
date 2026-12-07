// document.addEventListener("DOMContentLoaded", function () {


//     // ============================================================
//     // MOBILE NAVIGATION
//     // ============================================================

//     const mobileMenuButton =
//         document.getElementById("mobileMenuButton");

//     const mobileNav =
//         document.getElementById("mobileNav");


//     if (mobileMenuButton && mobileNav) {


//         // --------------------------------------------------------
//         // OPEN / CLOSE MOBILE MENU
//         // --------------------------------------------------------

//         mobileMenuButton.addEventListener("click", function () {

//             mobileMenuButton.classList.toggle("active");

//             mobileNav.classList.toggle("active");


//             // Update accessibility attribute

//             const isOpen =
//                 mobileNav.classList.contains("active");

//             mobileMenuButton.setAttribute(
//                 "aria-expanded",
//                 isOpen
//             );

//         });


//         // --------------------------------------------------------
//         // CLOSE MENU AFTER CLICKING A LINK
//         // --------------------------------------------------------

//         const mobileNavLinks =
//             mobileNav.querySelectorAll("a");


//         mobileNavLinks.forEach(function (link) {

//             link.addEventListener("click", function () {

//                 mobileMenuButton.classList.remove("active");

//                 mobileNav.classList.remove("active");

//                 mobileMenuButton.setAttribute(
//                     "aria-expanded",
//                     "false"
//                 );

//             });

//         });

//     }


//     // ============================================================
//     // SCROLL REVEAL ANIMATION
//     // ============================================================

//     const revealElements =
//         document.querySelectorAll(".reveal");


//     if ("IntersectionObserver" in window) {


//         const observer =
//             new IntersectionObserver(
//                 function (entries) {


//                     entries.forEach(function (entry) {


//                         if (entry.isIntersecting) {


//                             entry.target.classList.add(
//                                 "visible"
//                             );


//                             observer.unobserve(
//                                 entry.target
//                             );

//                         }

//                     });


//                 },
//                 {
//                     threshold: 0.12
//                 }
//             );


//         revealElements.forEach(function (element) {

//             observer.observe(element);

//         });


//     } else {


//         // Fallback for older browsers

//         revealElements.forEach(function (element) {

//             element.classList.add("visible");

//         });

//     }


//     // ============================================================
//     // DJANGO MESSAGE AUTO-HIDE
//     // ============================================================

//     const messages =
//         document.querySelectorAll(".message");


//     messages.forEach(function (message) {


//         setTimeout(function () {

//             message.classList.add("hide");

//         }, 5000);


//     });


// });

document.addEventListener("DOMContentLoaded", function () {

    /* =========================================================
       MOBILE NAVIGATION
       ========================================================= */

    const mobileMenuButton =
        document.getElementById("mobileMenuButton");

    const mobileNav =
        document.getElementById("mobileNav");

    if (mobileMenuButton && mobileNav) {

        mobileMenuButton.addEventListener("click", function () {

            mobileMenuButton.classList.toggle("active");

            mobileNav.classList.toggle("open");

            const isOpen =
                mobileNav.classList.contains("open");

            mobileMenuButton.setAttribute(
                "aria-expanded",
                isOpen
            );
        });


        const mobileNavLinks =
            mobileNav.querySelectorAll("a");

        mobileNavLinks.forEach(function (link) {

            link.addEventListener("click", function () {

                mobileMenuButton.classList.remove("active");

                mobileNav.classList.remove("open");

                mobileMenuButton.setAttribute(
                    "aria-expanded",
                    "false"
                );
            });

        });
    }


    /* =========================================================
       SCROLL REVEAL ANIMATION
       ========================================================= */

    const revealElements =
        document.querySelectorAll(".reveal");

    if ("IntersectionObserver" in window) {

        const observer =
            new IntersectionObserver(
                function (entries) {

                    entries.forEach(function (entry) {

                        if (entry.isIntersecting) {

                            entry.target.classList.add("active");

                            observer.unobserve(entry.target);
                        }

                    });

                },
                {
                    threshold: 0.12
                }
            );


        revealElements.forEach(function (element) {

            observer.observe(element);

        });

    } else {

        revealElements.forEach(function (element) {

            element.classList.add("active");

        });

    }


    /* =========================================================
       DJANGO MESSAGE AUTO-HIDE
       ========================================================= */

    const messages =
        document.querySelectorAll(".message");

    messages.forEach(function (message) {

        setTimeout(function () {

            message.classList.add("hide");

        }, 5000);

    });

});