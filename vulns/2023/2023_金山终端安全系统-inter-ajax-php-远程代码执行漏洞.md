---
title: 金山终端安全系统 /inter/ajax.php 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 金山终端安全系统
published: '2023-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/POXHp0y8q1cGmpbHLJWYp8FF47yT0ygVIY32xYvmte1FaNnq8Ekllu-s3Xjnl3-vX6-qcMpFrDt3R1JAkV7qmXgkmncwGS_vsa0Gf4XYWZJjL6YAZFb0su7wfRM
references:
- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F.md
- https://idocdown.com/app/articles/blogs/detail/11146
- https://x.threatbook.com/v5/article?threatInfoID=110014
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%B1%B1/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9FV9.0%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://0x20h.com/p/6fcd.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%20V8-V9%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/YinWC/2021hvv_vul/blob/master/0419/%E9%87%91%E5%B1%B1%20V8%20-V9%20%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E%E5%90%88%E9%9B%86.md
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%B1%B1%20V8%20%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%20pdf_maker.php%20%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 金山终端安全系统 /inter/ajax.php 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/POXHp0y8q1cGmpbHLJWYp8FF47yT0ygVIY32xYvmte1FaNnq8Ekllu-s3Xjnl3-vX6-qcMpFrDt3R1JAkV7qmXgkmncwGS_vsa0Gf4XYWZJjL6YAZFb0su7wfRM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：金山终端安全系统
- **收录日期**：2023-08-14
- **PoC 状态**：Not yet public

## 描述

金山终端安全系统 /inter/ajax.php 远程代码执行漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ax1sX/SecurityList/blob/main/Other_OA/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F.md
- https://idocdown.com/app/articles/blogs/detail/11146
- https://x.threatbook.com/v5/article?threatInfoID=110014
- https://github.com/adysec/POC/blob/main/wpoc/%E9%87%91%E5%B1%B1/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9FV9.0%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://0x20h.com/p/6fcd.html
- https://github.com/tzwlhack/Vulnerability/blob/main/%E9%87%91%E5%B1%B1%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%20V8-V9%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://github.com/YinWC/2021hvv_vul/blob/master/0419/%E9%87%91%E5%B1%B1%20V8%20-V9%20%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%E6%BC%8F%E6%B4%9E%E5%90%88%E9%9B%86.md
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/%E9%87%91%E5%B1%B1%20V8%20%E7%BB%88%E7%AB%AF%E5%AE%89%E5%85%A8%E7%B3%BB%E7%BB%9F%20pdf_maker.php%20%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
