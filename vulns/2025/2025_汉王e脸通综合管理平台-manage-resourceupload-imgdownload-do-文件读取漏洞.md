---
title: 汉王e脸通综合管理平台 /manage/resourceUpload/imgDownload.do 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,HW-2025
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-07-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eejVZf0Gm3dhR0uBmBtY4RZ9KnwXL3OCB314gJx7ZXClm-BGxZGlvnpdS82vthSO1KhZyhGEnO82qoRnuuYED_eL3fXRu1N_qiwfrT7zKeIv2CsLHzcCApr5UgfOLDcKr-sQtA92V2KfadAPw78JUk47Dg
references:
- https://mrxn.net/jswz/hanvon-efacego-resourceUpload-imgDownload-fileread.html
- https://cn-sec.com/archives/4148222.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/leyiang12138/-POC-/tree/main/%E6%B1%89%E7%8E%8Be%E8%84%B8%E9%80%9A%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0imgDownload.do%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
---

# 汉王e脸通综合管理平台 /manage/resourceUpload/imgDownload.do 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eejVZf0Gm3dhR0uBmBtY4RZ9KnwXL3OCB314gJx7ZXClm-BGxZGlvnpdS82vthSO1KhZyhGEnO82qoRnuuYED_eL3fXRu1N_qiwfrT7zKeIv2CsLHzcCApr5UgfOLDcKr-sQtA92V2KfadAPw78JUk47Dg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,HW-2025
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-07-11
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是一款用于智慧园区管理的综合性平台，提供多种功能以支持园区的高效管理。该平台的 imgDownload.do 接口存在任意文件读取漏洞，攻击者可以通过该漏洞未授权访问服务器上的敏感文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hanvon-efacego-resourceUpload-imgDownload-fileread.html
- https://cn-sec.com/archives/4148222.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/4294684.html
- https://github.com/leyiang12138/-POC-/tree/main/%E6%B1%89%E7%8E%8Be%E8%84%B8%E9%80%9A%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0imgDownload.do%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
