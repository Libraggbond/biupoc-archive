---
title: 海康威视综合安防管理平台 applyST 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: 海康威视
product: 海康威视综合安防管理平台
published: '2024-12-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FZexTgm3FBywCLTrjRJ-5JocJOWuJBj4eyW8F5qOpzml9oWuTDwihwbM3SwHBukbGQ8B5wU7ypLMd73yOGAEGPiv4r1sgFk88zJ0XWglZn2Cr3eozHFtpuzHHipMwLjj
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://ddpoc.com/DVB-2024-8590.html
- https://www.secevery.com/toBugInfo?id=1869305324051939329
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0applyAutoLoginTicket%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 海康威视综合安防管理平台 applyST 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FZexTgm3FBywCLTrjRJ-5JocJOWuJBj4eyW8F5qOpzml9oWuTDwihwbM3SwHBukbGQ8B5wU7ypLMd73yOGAEGPiv4r1sgFk88zJ0XWglZn2Cr3eozHFtpuzHHipMwLjj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：海康威视综合安防管理平台
- **收录日期**：2024-12-18
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E8%BF%90%E8%A1%8C%E7%AE%A1%E7%90%86%E4%B8%AD%E5%BF%83applyST%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-33936).md
- https://ddpoc.com/DVB-2024-8590.html
- https://www.secevery.com/toBugInfo?id=1869305324051939329
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0applyAutoLoginTicket%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
