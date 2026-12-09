---
title: 用友 NC /servlet/~ic/uap.pub.ae.model.handle.ModelHandleServlet 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 用友
product: 用友NC
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kY4TV04WjWNLMpmN9xyxWrhMHw9pel9clxuSB1NVmF26mXK6Sz6s8dwBPW-3J8yqFKuANLE7EeVTzK4dxpyEXFOsYB3fS2pNM06OooAc9XiuQlSLfc-SWmxpIv7voSPEH2EEwg
references:
- https://jeyiuwai.pages.dev/posts/0-day-%E6%8C%96%E6%8E%98%E7%94%A8%E5%8F%8B-nc-modelhandleservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/wafinfo/NCTOOls
- https://cn-sec.com/archives/2251085.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://jeyiuwai.pages.dev/categories/
- https://buaq.net/go-201748.html
- https://cn-sec.com/archives/3004152.html
- https://github.com/Chave0v0/YONYOU-TOOL
---

# 用友 NC /servlet/~ic/uap.pub.ae.model.handle.ModelHandleServlet 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kY4TV04WjWNLMpmN9xyxWrhMHw9pel9clxuSB1NVmF26mXK6Sz6s8dwBPW-3J8yqFKuANLE7EeVTzK4dxpyEXFOsYB3fS2pNM06OooAc9XiuQlSLfc-SWmxpIv7voSPEH2EEwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：用友NC
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

用友 NC 是一种商业级的企业资源规划云平台，为企业提供全面的管理解决方案，包括财务管理、采购管理、销售管理、人力资源管理等功能，实现企业的数字化转型和业务流程优化。用友 NC 存在反序列化代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://jeyiuwai.pages.dev/posts/0-day-%E6%8C%96%E6%8E%98%E7%94%A8%E5%8F%8B-nc-modelhandleservlet-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://github.com/wafinfo/NCTOOls
- https://cn-sec.com/archives/2251085.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://jeyiuwai.pages.dev/categories/
- https://buaq.net/go-201748.html
- https://cn-sec.com/archives/3004152.html
- https://github.com/Chave0v0/YONYOU-TOOL
