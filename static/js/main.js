/**
 * View layer only — fetch API + render DOM. No inference / SQL.
 */
(function () {
  var RESULT_KEY = "les_recommend_result";

  function selectChip(group, chip) {
    var row = chip.closest(".chip-row");
    if (!row) {
      return;
    }

    row.querySelectorAll(".chip").forEach(function (item) {
      item.classList.remove("selected");
    });
    chip.classList.add("selected");

    var hidden = document.getElementById(group);
    if (hidden) {
      hidden.value = chip.getAttribute("data-value") || "";
    }
  }

  function bindChips() {
    document.querySelectorAll(".chip-row").forEach(function (row) {
      var group = row.getAttribute("data-group");
      row.querySelectorAll(".chip").forEach(function (chip) {
        chip.addEventListener("click", function () {
          selectChip(group, chip);
        });
      });
    });
  }

  function showError(el, message) {
    if (!el) {
      return;
    }
    el.textContent = message;
    el.hidden = false;
  }

  function hideError(el) {
    if (!el) {
      return;
    }
    el.textContent = "";
    el.hidden = true;
  }

  function bindRecommendForm() {
    var form = document.getElementById("recommend-form");
    if (!form) {
      return;
    }

    var errorEl = document.getElementById("form-error");
    var submitBtn = document.getElementById("submit-btn");

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      hideError(errorEl);

      var purpose = document.getElementById("purpose");
      var budget = document.getElementById("budget");
      if (!purpose || !purpose.value || !budget || !budget.value) {
        showError(errorEl, "Vui lòng chọn nhu cầu và ngân sách.");
        return;
      }

      var payload = {
        purpose: purpose.value,
        budget: budget.value,
        ram: (document.getElementById("ram") || {}).value || "",
        gpu: (document.getElementById("gpu") || {}).value || "",
        screen: (document.getElementById("screen") || {}).value || "",
        battery: (document.getElementById("battery") || {}).value || "",
        brand: (document.getElementById("brand") || {}).value || "",
      };

      if (submitBtn) {
        submitBtn.disabled = true;
      }

      fetch("/api/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      })
        .then(function (response) {
          return response.json().then(function (body) {
            return { ok: response.ok, body: body };
          });
        })
        .then(function (result) {
          if (!result.body.success) {
            showError(errorEl, result.body.error || "Không tư vấn được.");
            return;
          }
          sessionStorage.setItem(RESULT_KEY, JSON.stringify(result.body.data));
          window.location.href = "/result";
        })
        .catch(function () {
          showError(errorEl, "Không kết nối được máy chủ.");
        })
        .finally(function () {
          if (submitBtn) {
            submitBtn.disabled = false;
          }
        });
    });
  }

  function escapeHtml(text) {
    return String(text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderProductImage(laptop, small) {
    var cls = small ? "product-image small" : "product-image";
    var name = (laptop && laptop.name) || "Laptop";
    var src = laptop && laptop.image ? String(laptop.image).trim() : "";
    if (src) {
      return (
        '<div class="' +
        cls +
        '"><img src="' +
        escapeHtml(src) +
        '" alt="' +
        escapeHtml(name) +
        '" loading="lazy"></div>'
      );
    }
    return '<div class="' + cls + '"><i data-lucide="laptop"></i></div>';
  }

  function renderResultPage() {
    var content = document.getElementById("result-content");
    if (!content) {
      return;
    }

    var empty = document.getElementById("result-empty");
    var raw = sessionStorage.getItem(RESULT_KEY);
    if (!raw) {
      if (empty) {
        empty.hidden = false;
      }
      return;
    }

    var data;
    try {
      data = JSON.parse(raw);
    } catch (error) {
      if (empty) {
        empty.hidden = false;
      }
      return;
    }

    content.hidden = false;
    if (empty) {
      empty.hidden = true;
    }

    var facts = data.facts || {};
    var factsEl = document.getElementById("result-facts");
    if (factsEl) {
      var parts = ["Dựa trên " + (facts.purpose || "") + " · ngân sách ≤ " + (facts.budget || "") + " triệu"];
      if (facts.gpu) {
        parts.push("GPU " + facts.gpu);
      }
      if (facts.brand && facts.brand !== "Không quan trọng") {
        parts.push(facts.brand);
      }
      factsEl.textContent = parts.join(" · ");
    }

    var recommended = data.recommended;
    var noneEl = document.getElementById("result-none");
    var foundEl = document.getElementById("result-found");
    if (!recommended) {
      if (noneEl) {
        noneEl.hidden = false;
      }
      if (foundEl) {
        foundEl.hidden = true;
      }
      return;
    }

    if (noneEl) {
      noneEl.hidden = true;
    }
    if (foundEl) {
      foundEl.hidden = false;
    }

    var cf = data.confidence_percent || 0;
    var recImage = document.getElementById("rec-image");
    if (recImage) {
      var tmp = document.createElement("div");
      tmp.innerHTML = renderProductImage(recommended, false);
      var next = tmp.firstChild;
      if (next) {
        recImage.replaceWith(next);
        next.id = "rec-image";
      }
    }
    document.getElementById("rec-name").textContent = recommended.name;
    document.getElementById("rec-specs").textContent =
      recommended.cpu + " · " + recommended.gpu + " · " + recommended.ram + " · " + recommended.ssd;
    document.getElementById("rec-price").textContent = Number(recommended.price).toFixed(1) + " triệu";
    document.getElementById("rec-cf").textContent = "CF " + cf + "%";
    document.getElementById("cf-percent-label").textContent = cf + "%";
    document.getElementById("cf-fill").style.width = cf + "%";

    var link = document.getElementById("rec-link");
    if (recommended.link) {
      link.href = recommended.link;
      link.hidden = false;
    } else {
      link.hidden = true;
    }

    var explanation = data.explanation || {};
    var reasons = explanation.reasons || [];
    var reasonList = document.getElementById("reason-list");
    reasonList.innerHTML = reasons
      .map(function (reason) {
        return (
          '<li><span class="reason-icon"><i data-lucide="check"></i></span>' +
          "<div><strong>" +
          escapeHtml(reason) +
          "</strong></div></li>"
        );
      })
      .join("");

    var rules = explanation.fired_rules || [];
    document.getElementById("rules-list").innerHTML = rules
      .map(function (rule) {
        return (
          '<div class="rule-row"><span class="rule-id">' +
          escapeHtml(rule.id) +
          "</span><div><p>" +
          escapeHtml(rule.explain || "") +
          '</p><p class="rule-cf">CF ' +
          Number(rule.cf).toFixed(2) +
          "</p></div></div>"
        );
      })
      .join("");

    var runners = data.runners || [];
    var runnersWrap = document.getElementById("runners-wrap");
    var runnersGrid = document.getElementById("runners-grid");
    if (runners.length) {
      runnersWrap.hidden = false;
      runnersGrid.innerHTML = runners
        .map(function (item) {
          return (
            '<article class="product-card">' +
            renderProductImage(item, true) +
            '<div class="product-body">' +
            '<span class="badge badge-muted">Đáng cân nhắc</span><h3>' +
            escapeHtml(item.name) +
            '</h3><p class="specs">' +
            escapeHtml(item.cpu) +
            " · " +
            escapeHtml(item.gpu) +
            " · " +
            escapeHtml(item.ram) +
            '</p><div class="price-row"><strong>' +
            Number(item.price).toFixed(1) +
            " triệu</strong></div></div></article>"
          );
        })
        .join("");
    } else {
      runnersWrap.hidden = true;
    }

    if (window.lucide && window.lucide.createIcons) {
      window.lucide.createIcons();
    }
  }

  function fillLaptopSelect(select, laptops) {
    var html = '<option value="">— Chọn laptop —</option>';
    laptops.forEach(function (item) {
      html += '<option value="' + escapeHtml(item.id) + '">' + escapeHtml(item.name) + "</option>";
    });
    select.innerHTML = html;
  }

  function bindComparePage() {
    var form = document.getElementById("compare-form");
    if (!form) {
      return;
    }

    var selectA = document.getElementById("laptop_a");
    var selectB = document.getElementById("laptop_b");
    var errorEl = document.getElementById("compare-error");
    var wrap = document.getElementById("compare-table-wrap");
    var tbody = document.getElementById("compare-tbody");

    fetch("/api/laptops")
      .then(function (response) {
        return response.json();
      })
      .then(function (body) {
        if (!body.success) {
          showError(errorEl, body.error || "Không tải được danh sách laptop.");
          return;
        }
        fillLaptopSelect(selectA, body.data.laptops || []);
        fillLaptopSelect(selectB, body.data.laptops || []);
      })
      .catch(function () {
        showError(errorEl, "Không kết nối được máy chủ.");
      });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      hideError(errorEl);
      if (wrap) {
        wrap.hidden = true;
      }

      var idA = selectA.value;
      var idB = selectB.value;
      if (!idA || !idB) {
        showError(errorEl, "Vui lòng chọn hai laptop.");
        return;
      }

      fetch("/api/compare", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ laptop_a: idA, laptop_b: idB }),
      })
        .then(function (response) {
          return response.json();
        })
        .then(function (body) {
          if (!body.success) {
            showError(errorEl, body.error || "Không so sánh được.");
            return;
          }
          var table = body.data;
          document.getElementById("compare-name-a").textContent = table.name_a;
          document.getElementById("compare-name-b").textContent = table.name_b;
          tbody.innerHTML = (table.rows || [])
            .map(function (row) {
              var cellA =
                '<td class="' +
                (row.winner === "a" ? "win" : "") +
                '">' +
                (row.winner === "a" ? '<span class="tick">✔</span> ' : "") +
                escapeHtml(row.value_a) +
                "</td>";
              var cellB =
                '<td class="' +
                (row.winner === "b" ? "win" : "") +
                '">' +
                (row.winner === "b" ? '<span class="tick">✔</span> ' : "") +
                escapeHtml(row.value_b) +
                "</td>";
              return (
                '<tr><td class="attr">' +
                escapeHtml(row.label) +
                "</td>" +
                cellA +
                cellB +
                "</tr>"
              );
            })
            .join("");
          wrap.hidden = false;
        })
        .catch(function () {
          showError(errorEl, "Không kết nối được máy chủ.");
        });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    bindChips();
    bindRecommendForm();
    renderResultPage();
    bindComparePage();

    var batteryHidden = document.getElementById("battery");
    if (batteryHidden && batteryHidden.value) {
      var batteryRow = document.querySelector('.chip-row[data-group="battery"]');
      if (batteryRow) {
        batteryRow.querySelectorAll(".chip").forEach(function (chip) {
          if (chip.getAttribute("data-value") === batteryHidden.value) {
            chip.classList.add("selected");
          }
        });
      }
    }
  });
})();
