---
title: 海康威视综合安防管理平台 /api/packages 前台任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3P2TXVzK5oqr6_HShCxszJ43gRIHliuN1RlS-vCOEc5TLNgzXXqi_JXPZtn3YU1bSNqU1BV0g0S8CnqQIZI40d8TpNLAHTwR_4MolwF1x3HoTszID9EBndP16k9AtDm_8qIitA66aA6e-Lcg
references:
- https://github.com/zan8in/pocwiki/blob/main/HiKVISION_%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0_%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/639514473
- https://stack.chaitin.com/vuldb/detail/2f54e0b7-cf34-4778-8065-a4cc111c6b5c
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://www.sltoq.com/itc/2023/1228/c16927a166933/page.htm
- https://net.xju.edu.cn/info/1158/1512.htm
- https://blog.csdn.net/y995zq/article/details/134513324
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20files%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
---

# 海康威视综合安防管理平台 /api/packages 前台任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3P2TXVzK5oqr6_HShCxszJ43gRIHliuN1RlS-vCOEc5TLNgzXXqi_JXPZtn3YU1bSNqU1BV0g0S8CnqQIZI40d8TpNLAHTwR_4MolwF1x3HoTszID9EBndP16k9AtDm_8qIitA66aA6e-Lcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/HiKVISION_%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0_%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/639514473
- https://stack.chaitin.com/vuldb/detail/2f54e0b7-cf34-4778-8065-a4cc111c6b5c
- https://www.hikvision.com/cn/support/CybersecurityCenter/SecurityNotices/2023-03/
- https://www.sltoq.com/itc/2023/1228/c16927a166933/page.htm
- https://net.xju.edu.cn/info/1158/1512.htm
- https://blog.csdn.net/y995zq/article/details/134513324
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20files%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
- https://adm8n.github.io/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86isecure%20center%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
