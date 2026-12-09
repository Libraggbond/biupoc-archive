---
title: 视联指挥调度平台 /api/client/fileupload.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 视联指挥调度平台
published: '2024-02-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AWEkCWIo1yhwQoEmI-aIC2kzO95_0JtoMvKyi-zhRDAyimSTwfkVfT8CGpL_jhifoBkGlXDw-bxbvhLq_0IdxYTlSjZWdThliVxCw9HboK2w5WP5xwGYJfIQwKAD6D-OVZu58l135w
references:
- https://cloud.tencent.com/developer/article/2440967
- https://cn-sec.com/archives/2413742.html
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://www.ddpoc.com/DVB-2023-5581.html
- https://github.com/Sec-Fork/POC-20241008
---

# 视联指挥调度平台 /api/client/fileupload.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AWEkCWIo1yhwQoEmI-aIC2kzO95_0JtoMvKyi-zhRDAyimSTwfkVfT8CGpL_jhifoBkGlXDw-bxbvhLq_0IdxYTlSjZWdThliVxCw9HboK2w5WP5xwGYJfIQwKAD6D-OVZu58l135w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：视联指挥调度平台
- **收录日期**：2024-02-20
- **PoC 状态**：Not yet public

## 描述

视联指挥调度平台存在 /api/client/fileupload.php 任意文件上传漏洞，攻击者可利用此漏洞获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2440967
- https://cn-sec.com/archives/2413742.html
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://www.ddpoc.com/DVB-2023-5581.html
- https://github.com/Sec-Fork/POC-20241008
