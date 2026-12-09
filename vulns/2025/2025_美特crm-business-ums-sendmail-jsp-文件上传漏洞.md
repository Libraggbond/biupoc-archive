---
title: 美特CRM /business/ums/sendmail.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2025
vendor: 美特
product: 美特CRM
published: '2025-07-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h0jduLXJqANg8Jv2ITl6rJaEu1CxNT1LdQ5Owac92rFmyODXU3-K3yODumNHzzi3MV1aeRF3-N5FIJlgmdaGyCWaTHOP8jbQzdOZTyr6PGawAQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://cn-sec.com/archives/4923415.html
- https://www.gm7.org/archives/51598
- https://security.zone.ci/secarticles/wx/511871.html
- https://cn-sec.com/archives/4319757.html
- https://nosec.org/m/share/5903.html
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://github.com/0day404/HV-2024-POC/blob/main/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# 美特CRM /business/ums/sendmail.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h0jduLXJqANg8Jv2ITl6rJaEu1CxNT1LdQ5Owac92rFmyODXU3-K3yODumNHzzi3MV1aeRF3-N5FIJlgmdaGyCWaTHOP8jbQzdOZTyr6PGawAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2025
- **影响产品**：美特CRM
- **收录日期**：2025-07-23
- **PoC 状态**：Not yet public

## 描述

美特 CRM 是一款企业管理系统，主要用于客户关系管理。该漏洞存在于 /business/ums/sendmail.jsp 接口中，攻击者可以通过文件上传功能上传恶意脚本文件，从而在服务器上执行任意代码，可能导致敏感信息泄露、数据篡改或服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/MetaCRM/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7039.html
- https://cn-sec.com/archives/2742752.html
- https://cn-sec.com/archives/4923415.html
- https://www.gm7.org/archives/51598
- https://security.zone.ci/secarticles/wx/511871.html
- https://cn-sec.com/archives/4319757.html
- https://nosec.org/m/share/5903.html
- https://leeyuxun.github.io/MetaCRM6%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://github.com/0day404/HV-2024-POC/blob/main/MetaCRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
