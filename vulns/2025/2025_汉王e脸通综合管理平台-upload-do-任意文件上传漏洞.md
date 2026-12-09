---
title: 汉王e脸通综合管理平台 upload.do 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6XZVdoAq-d40qZJ4URY8GPW9EXKv3k4fez8hQOtHAYDxiN1d4xaFG7p3V0bF7j2mIPqC4xv_qjJaXT9QKKDDXdX2ADZX0B872ev2v2XS1K_A6TtNVKZQZMQbtq7P
references:
- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4279490.html
- https://cn-sec.com/archives/4274215.html
- https://cn-sec.com/archives/4236349.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
---

# 汉王e脸通综合管理平台 upload.do 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6XZVdoAq-d40qZJ4URY8GPW9EXKv3k4fez8hQOtHAYDxiN1d4xaFG7p3V0bF7j2mIPqC4xv_qjJaXT9QKKDDXdX2ADZX0B872ev2v2XS1K_A6TtNVKZQZMQbtq7P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1916800796299411457
- https://github.com/kk12-30/2025hvv
- https://cn-sec.com/archives/4279490.html
- https://cn-sec.com/archives/4274215.html
- https://cn-sec.com/archives/4236349.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.zhihu.com/question/652641802/answer/1927524838223901200
