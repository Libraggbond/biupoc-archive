---
title: 锐明技术Crocus系统 Upload存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: Crocus系统Upload
published: '2025-08-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c49mobbJH0gXU80MencPpfLe7aT-hfrpJxXQMLex4PofpOXAWjh2tGjUukuB0O2VfsROSYZHNicGYCvrXJbx66YTJ_E41OZTlop1DRY0ptzACGNkdqug4A
references:
- https://starmap.dbappsecurity.com.cn/info/7224
- https://cn-sec.com/archives/4960700.html
- https://cn-sec.com/archives/4395996.html
- https://cn-sec.com/archives/4485485.html
- https://www.ddpoc.com/DVB-2025-9880.html
- https://cn-sec.com/archives/tag/crocus
---

# 锐明技术Crocus系统 Upload存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c49mobbJH0gXU80MencPpfLe7aT-hfrpJxXQMLex4PofpOXAWjh2tGjUukuB0O2VfsROSYZHNicGYCvrXJbx66YTJ_E41OZTlop1DRY0ptzACGNkdqug4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：Crocus系统Upload
- **收录日期**：2025-08-07
- **PoC 状态**：Not yet public

## 描述

锐明技术Crocus系统的Upload功能存在任意文件上传漏洞，由于未对上传文件的类型、内容及路径进行严格校验，攻击者可上传恶意文件至服务器，结合路径拼接缺陷实现目录穿越，最终可能导致远程代码执行（RCE）或服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://starmap.dbappsecurity.com.cn/info/7224
- https://cn-sec.com/archives/4960700.html
- https://cn-sec.com/archives/4395996.html
- https://cn-sec.com/archives/4485485.html
- https://www.ddpoc.com/DVB-2025-9880.html
- https://cn-sec.com/archives/tag/crocus
