---
title: 畅捷通 T+ FileUploadHandler.ashx 存在文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 畅捷通T+
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RcusHELx9kRZzsUOYjKGsKnkIGcJzxK4S5YYZSM5GZPo-NGA_wRQB8UO1eEdTjYcH7gKO1oIjNtEoRfE6duylgAE8cmJSej3Ddw5h2Mk7ap1QtHAN_ZQtQ
references:
- https://stack.chaitin.com/vuldb/detail/1d83472c-4486-46a6-a575-61bca91a99ce
---

# 畅捷通 T+ FileUploadHandler.ashx 存在文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RcusHELx9kRZzsUOYjKGsKnkIGcJzxK4S5YYZSM5GZPo-NGA_wRQB8UO1eEdTjYcH7gKO1oIjNtEoRfE6duylgAE8cmJSej3Ddw5h2Mk7ap1QtHAN_ZQtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：畅捷通T+
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

畅捷通T+系统的 FileUploadHandler.ashx 接口存在任意文件上传漏洞。攻击者可以通过发送特制的POST请求，利用该接口上传包含恶意代码的文件，并在服务器上执行该文件。由于缺乏对上传文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/1d83472c-4486-46a6-a575-61bca91a99ce
