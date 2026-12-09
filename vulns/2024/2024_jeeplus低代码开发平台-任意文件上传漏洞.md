---
title: JeePlus低代码开发平台 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: jeeplus
product: JeePlus
published: '2024-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ojh8LzrEJgEMcxvK9BB7BjZzVxR1okgqWMMYBhRymNH5D24KWowtyRoSztqOv03hYze_lqEsz-T9ptFuojmF7Ep4MSM4lxrtPoao4NsiZPo
references:
- https://www.cnblogs.com/pt007/p/11956111.html
- https://github.com/admin772/POC/blob/main/JeecgBoot/Jeecg%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2517557.html
- https://www.syue.com/News/Bug/36798_2.html
- https://github.com/zan8in/wy876-POC
- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381544957762338866
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-37055
---

# JeePlus低代码开发平台 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ojh8LzrEJgEMcxvK9BB7BjZzVxR1okgqWMMYBhRymNH5D24KWowtyRoSztqOv03hYze_lqEsz-T9ptFuojmF7Ep4MSM4lxrtPoao4NsiZPo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：JeePlus
- **收录日期**：2024-12-16
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/pt007/p/11956111.html
- https://github.com/admin772/POC/blob/main/JeecgBoot/Jeecg%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2517557.html
- https://www.syue.com/News/Bug/36798_2.html
- https://github.com/zan8in/wy876-POC
- https://github.com/adysec/POC/blob/main/wpoc/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0/JeePlus%E4%BD%8E%E4%BB%A3%E7%A0%81%E5%BC%80%E5%8F%91%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://developer.volcengine.com/articles/7381544957762338866
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-37055
