---
title: 昂捷CRM RptHelperSave接口存在XSS漏洞
cve: ''
severity: 低危
type: XSS
vendor: ''
product: 昂捷CRM
published: '2025-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FnnxahYnBy1PMvik5MiJNlnE40MyG5dkPHbZ2jfxRN2oiIBnEk78-eGSfQbIEacMaUBRvrwBu-o40vd9ha-zV277n_TtGbI
references:
- https://www.ddpoc.com/DVB-2025-9906.html
---

# 昂捷CRM RptHelperSave接口存在XSS漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FnnxahYnBy1PMvik5MiJNlnE40MyG5dkPHbZ2jfxRN2oiIBnEk78-eGSfQbIEacMaUBRvrwBu-o40vd9ha-zV277n_TtGbI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：昂捷CRM
- **收录日期**：2025-08-14
- **PoC 状态**：Not yet public

## 描述

昂捷CRM系统的RptHelperSave接口存在存储型XSS漏洞，攻击者可通过提交包含恶意脚本的helpcontent参数，当管理员或其他用户查看相关内容时，恶意代码将在浏览器中执行，可能导致会话劫持、数据泄露等安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9906.html
