---
title: 致远OA fileUpload.do 权限绕过致文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 致远
product: 致远OA
published: '2024-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/etJuFLMIQg2RXBmJgnhQ6gMv0V1b2nzph_do_8OdUV1DQ9lTJbIAVaZbYuLjSE9zZXJJzhNzOTv8VXH12xlipl4QpN0XybnMpis7Cg8ASISzL4s
references:
- https://stack.chaitin.com/vuldb/detail/fb5354a3-7815-46f3-b6f4-9482281020ad
---

# 致远OA fileUpload.do 权限绕过致文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/etJuFLMIQg2RXBmJgnhQ6gMv0V1b2nzph_do_8OdUV1DQ9lTJbIAVaZbYuLjSE9zZXJJzhNzOTv8VXH12xlipl4QpN0XybnMpis7Cg8ASISzL4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：致远OA
- **收录日期**：2024-06-05
- **PoC 状态**：Not yet public

## 描述

致远OA的 fileUpload.do 接口存在严重的权限绕过漏洞。攻击者可以利用路径遍历技术和特制的 multipart/form-data 请求，绕过系统的权限检查，将包含恶意代码的文件上传至服务器。上传的文件可以是任意类型，例如图片文件（.png）。通过进一步的操作，攻击者可以将上传的文件改名为 JSP 文件，并在服务器上执行，导致远程代码执行，从而使攻击者获得对系统的完全控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/fb5354a3-7815-46f3-b6f4-9482281020ad
