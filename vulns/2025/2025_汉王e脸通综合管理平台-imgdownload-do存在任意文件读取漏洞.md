---
title: 汉王e脸通综合管理平台 imgDownload.do存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z0YZQKeA3hIRNG9jXJfN_tP_k-oksEiTpHwXejRlV25PudVOigq8Mh2dL56e59qqhXnF7Sq5Xb9d0IMA-kwdyggDQcHdUCeYmkrEh39o7YIQ87-mkAf7Og9hALHQmvf1WPe-gJ_kVQ
references:
- https://github.com/EagleVast/HanWang-Arbitrary-file-reading-poc
- https://mrxn.net/jswz/hanvon-efacego-resourceUpload-imgDownload-fileread.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://github.com/leyiang12138/-POC-
- https://github.com/LJY00008888/-POC
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 汉王e脸通综合管理平台 imgDownload.do存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z0YZQKeA3hIRNG9jXJfN_tP_k-oksEiTpHwXejRlV25PudVOigq8Mh2dL56e59qqhXnF7Sq5Xb9d0IMA-kwdyggDQcHdUCeYmkrEh39o7YIQ87-mkAf7Og9hALHQmvf1WPe-gJ_kVQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-06-04
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台imgDownload.do存在任意文件读取漏洞，任意文件读取漏洞是指web应用程序由于未对用户提供的文件路径参数进行充分校验和限制，导致攻击者可以通过构造特殊路径读取服务器本不应被访问的敏感文件的安全漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/EagleVast/HanWang-Arbitrary-file-reading-poc
- https://mrxn.net/jswz/hanvon-efacego-resourceUpload-imgDownload-fileread.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://github.com/kk12-30/2025hvv
- https://github.com/leyiang12138/-POC-
- https://github.com/LJY00008888/-POC
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
