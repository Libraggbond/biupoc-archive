---
title: 'window-name-domxss: window.name - DOM Cross-Site Scripting'
cve: ''
severity: 高危
type: ''
vendor: ''
product: window-name-domxss
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/headless/window-name-domxss.yaml
biupoc_url: https://poc.biu.life/ti/VnA4P0CLzJa5OJgf6jW5zfyzoJh4JL0UZj5LoIRL8PDOi-TqVgPXOWqI4yXLW6hwPB7strI8siOAM4MVVEJWADR5qnKymECQidTLBA
references:
- https://portswigger.net/web-security/cross-site-scripting/dom-based
- https://www.invicti.com/learn/dom-based-cross-site-scripting-dom-xss
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/11-Client-side_Testing/01-Testing_for_DOM-based_Cross_Site_Scripting
- http://www.webappsec.org/projects/articles/071105.html
- https://security.stackexchange.com/questions/64937/exploiting-xss-with-window-name-without-iframe
- http://xss.cx/examples/dom/xss-jsi-window.name-poc.html
- https://www.acunetix.com/blog/articles/finding-source-dom-based-xss-vulnerability-acunetix-wvs/
- https://bugzilla.mozilla.org/show_bug.cgi?id=444222
- https://github.com/wisec/domxsswiki/wiki/sources
- https://informatik.rub.de/wp-content/uploads/2021/11/AnalyzingDOMXss_StefanoDiPaola_Bochum.pdf
---

# window-name-domxss: window.name - DOM Cross-Site Scripting

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VnA4P0CLzJa5OJgf6jW5zfyzoJh4JL0UZj5LoIRL8PDOi-TqVgPXOWqI4yXLW6hwPB7strI8siOAM4MVVEJWADR5qnKymECQidTLBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：window-name-domxss
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The window-name is vulnerable to DOM based cross-site scripting.

## PoC

```yaml
id: window-name-domxss

info:
  name: window.name - DOM Cross-Site Scripting
  author: pdteam
  severity: high
  description: The window-name is vulnerable to DOM based cross-site scripting.
  reference:
    - https://public-firing-range.appspot.com/dom/index.html
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-79
  tags: headless,xss,domxss,vuln

headless:
  - steps:
      - action: setheader
        args:
          part: response
          key: Content-Security-Policy
          value: "default-src * 'unsafe-inline' 'unsafe-eval' data: blob:;"

      - action: script
        args:
          hook: true
          code: |
            () => {
              window.alerts = [];

              logger = found => window.alerts.push(found);

              function getStackTrace() {
                var stack;
                try {
                  throw new Error('');
                }
                catch (error) {
                  stack = error.stack || '';
                }
                stack = stack.split('\n').map(function (line) { return line.trim(); });
                return stack.splice(stack[0] == 'Error' ? 2 : 1);
              }
              window.name = "{{randstr_1}}'\"<>";

              var oldEval = eval;
              var oldDocumentWrite = document.write;
              var setter = Object.getOwnPropertyDescriptor(Element.prototype, 'innerHTML').set;
              Object.defineProperty(Element.prototype, 'innerHTML', {
                set: function innerHTML_Setter(val) {
                  if (val.includes("{{randstr_1}}'\"<>")) {
                    logger({sink: 'innerHTML', source: 'window.name', code: val, stack: getStackTrace()});
                  }
                  return setter.call(this, val)
                }
              });

              eval = function(data) {
                if (data.includes("{{randstr_1}}'\"<>")) {
                  logger({sink: 'eval' ,source: 'window.name', code: data, stack: getStackTrace()});
                }
                return oldEval.apply(this, arguments);
              };

              document.write = function(data) {
                if (data.includes("{{randstr_1}}'\"<>")) {
                  logger({sink: 'document.write' ,source: 'window.name', code: data, stack: getStackTrace()});
                }
                return oldEval.apply(this, arguments);
              };
            }

      - args:
          url: "{{BaseURL}}"
        action: navigate
      - action: waitload

      - action: script
        name: alerts
        args:
          code: |
            () => { window.alerts }

    matchers:
      - type: word
        part: alerts
        words:
          - "sink:"

    extractors:
      - type: kval
        part: alerts
        kval:
          - alerts
# digest: 4a0a0047304502202ed3f1d67affb1908c739330507cc53e5e36832cf99b1d58a298b0916c7daad7022100f39116f653e632f36d24b0666bdd98d3dbbf0c1dc0ebe509898cd36bdde99422:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_window-name-domxss-window-name-dom-cross-site-scripting.yaml`](../../pocs/2025/2025_window-name-domxss-window-name-dom-cross-site-scripting.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/headless/window-name-domxss.yaml
- https://portswigger.net/web-security/cross-site-scripting/dom-based
- https://www.invicti.com/learn/dom-based-cross-site-scripting-dom-xss
- https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/11-Client-side_Testing/01-Testing_for_DOM-based_Cross_Site_Scripting
- http://www.webappsec.org/projects/articles/071105.html
- https://security.stackexchange.com/questions/64937/exploiting-xss-with-window-name-without-iframe
- http://xss.cx/examples/dom/xss-jsi-window.name-poc.html
- https://www.acunetix.com/blog/articles/finding-source-dom-based-xss-vulnerability-acunetix-wvs/
- https://bugzilla.mozilla.org/show_bug.cgi?id=444222
- https://github.com/wisec/domxsswiki/wiki/sources
- https://informatik.rub.de/wp-content/uploads/2021/11/AnalyzingDOMXss_StefanoDiPaola_Bochum.pdf
