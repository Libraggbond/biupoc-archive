---
title: 内训宝企业培训平台 /upload/scorm 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 内训宝企业培训平台
published: '2025-01-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-xHe-3-JD-7knZaY28rP0pjcgXv2mTrzzpfxlXL_IzacvDXOCJv1qaTEVRIPih3N5EgYh4LmTRQgH2OeOlO2Gq28u5pGJVxJtzzi5mXkl4G3VULTw6m6
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8959.html
- https://cn-sec.com/archives/3752094.html
- https://cn-sec.com/archives/3604249.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E5%86%85%E8%AE%AD%E5%AE%9D
- https://www.nxb100.com/
---

# 内训宝企业培训平台 /upload/scorm 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-xHe-3-JD-7knZaY28rP0pjcgXv2mTrzzpfxlXL_IzacvDXOCJv1qaTEVRIPih3N5EgYh4LmTRQgH2OeOlO2Gq28u5pGJVxJtzzi5mXkl4G3VULTw6m6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：内训宝企业培训平台
- **收录日期**：2025-01-03
- **PoC 状态**：Not yet public

## 描述

内训宝企业培训平台是一款专注于企业内部培训的在线平台，由北京内训宝科技有限公司开发并提供服务。旨在为企业提供全方位、个性化的内部培训解决方案。通过该平台，企业可以轻松地组织和管理内部培训活动，提升员工的专业技能和综合素质，进而增强企业的竞争力。适用于多个行业和领域，包括但不限于企业管理、人力资源、金融行业、医疗行业等。其 /upload/scorm 接口存在文件上传漏洞，未经身份验证的攻击者可通过该漏洞上传恶意文件，在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2025-8959.html
- https://cn-sec.com/archives/3752094.html
- https://cn-sec.com/archives/3604249.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%86%85%E8%AE%AD%E5%AE%9D%E7%A7%91%E6%8A%80/%E5%86%85%E8%AE%AD%E5%AE%9Dscorm%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/%E5%86%85%E8%AE%AD%E5%AE%9D
- https://www.nxb100.com/
