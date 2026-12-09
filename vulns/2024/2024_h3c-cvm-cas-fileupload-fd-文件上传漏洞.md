---
title: H3C CVM /cas/fileUpload/fd 文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: H3C CVM
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eqlLVUsYUU6j_QeXSxGeoHnuFA0YGhHc8-pMdMf1QvUfXjYZvfy04pLKFoVwhE0yQpOlotdV5fkmketf4l8XjZWzPmc-QGHA
references:
- https://github.com/hackoadmin/POC2/blob/main/H3C/H3C-CVM-fd%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.aqtd.com/nd.jsp?id=7779
- https://cn-sec.com/archives/3388132.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/H3C/H3C-CVM-fd%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/h3c-cvm-arbitrary-file-upload.yaml
- https://cn-sec.com/archives/3386202.html
- https://www.tutusec.com/788.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/H3C%20CVM%20%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
---

# H3C CVM /cas/fileUpload/fd 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eqlLVUsYUU6j_QeXSxGeoHnuFA0YGhHc8-pMdMf1QvUfXjYZvfy04pLKFoVwhE0yQpOlotdV5fkmketf4l8XjZWzPmc-QGHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：H3C CVM
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

H3C Cloud Virtualization Manager (CVM) 是一款云虚拟化管理平台。该漏洞存在于文件上传功能中，攻击者可以通过上传特制的文件（如 JSP 文件），在服务器上执行恶意代码，进而可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/H3C/H3C-CVM-fd%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://www.aqtd.com/nd.jsp?id=7779
- https://cn-sec.com/archives/3388132.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/H3C/H3C-CVM-fd%E6%8E%A5%E5%8F%A3%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0.md
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/h3c-cvm-arbitrary-file-upload.yaml
- https://cn-sec.com/archives/3386202.html
- https://www.tutusec.com/788.html
- https://github.com/MY0723/2022-Hvv-POC/blob/main/H3C%20CVM%20%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
