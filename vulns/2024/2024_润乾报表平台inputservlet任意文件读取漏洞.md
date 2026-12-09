---
title: 润乾报表平台InputServlet任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: ''
product: 润乾报表
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/stvl9sXK_NI0MZve518eI0K7KE4_iuLz2yZ9sdxcIkmmnb9cRgpPAuZy-Rkg7REpCPwHvTmacuDDjkkpTY2p2RdxyAhBPR6UT2Q9X_jO5Tu-
references:
- https://www.ddpoc.com/DVB-2024-6758.html
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8%E5%B9%B3%E5%8F%B0InputServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8%E5%B9%B3%E5%8F%B0InputServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2662430.html
- https://cn-sec.com/archives/3034790.html
- https://6cloudtech.com/portal/article/index/id/1219.html
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
---

# 润乾报表平台InputServlet任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/stvl9sXK_NI0MZve518eI0K7KE4_iuLz2yZ9sdxcIkmmnb9cRgpPAuZy-Rkg7REpCPwHvTmacuDDjkkpTY2p2RdxyAhBPR6UT2Q9X_jO5Tu-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：润乾报表
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

润乾报表平台存在任意文件读取漏洞。此漏洞是由于InputServlet接口对用户发送的请求缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6758.html
- https://github.com/zan8in/wy876-POC/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8%E5%B9%B3%E5%8F%B0InputServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/0day404/HV-2024-POC/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8%E5%B9%B3%E5%8F%B0InputServlet%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2662430.html
- https://cn-sec.com/archives/3034790.html
- https://6cloudtech.com/portal/article/index/id/1219.html
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
