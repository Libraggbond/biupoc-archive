---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/menu/findModulePage.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EsfEZy5hOFGR3nbTyXcUMejWpt4PEs75KUltRhueJ0w_ILrBxIz2oLXRSQ9rLHC3i7Xu50O7nrA9raQPWlrqB-YqrRbrcumqJ54eP1URYMRIhoYeG9W6FyKj2EVXAFie2VYgIL_ykjjSHeYAn8Sf9vc
references:
- https://mrxn.net/jswz/trwfe-findModulePage-sqli.html
- https://cn-sec.com/archives/4748039.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://www.gm7.org/archives/13418
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/menu/findModulePage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EsfEZy5hOFGR3nbTyXcUMejWpt4PEs75KUltRhueJ0w_ILrBxIz2oLXRSQ9rLHC3i7Xu50O7nrA9raQPWlrqB-YqrRbrcumqJ54eP1URYMRIhoYeG9W6FyKj2EVXAFie2VYgIL_ykjjSHeYAn8Sf9vc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统中的/trwfe/login.jsp/.%2e/menu/findModulePage.do接口存在SQL注入漏洞，该接口用于加载系统菜单模块页面，由于未对sort、order等参数进行严格的输入校验和参数化处理，攻击者可构造恶意SQL语句片段注入到请求参数中，利用MySQL的sleep函数实现时间盲注，窃取数据库敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/trwfe-findModulePage-sqli.html
- https://cn-sec.com/archives/4748039.html
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
- https://www.gm7.org/archives/13418
