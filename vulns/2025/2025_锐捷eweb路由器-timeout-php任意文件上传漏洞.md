---
title: 锐捷EWEB路由器 timeout.php任意文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: 锐捷
product: 锐捷EWEB路由器
published: '2025-03-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WcBomuEFrb20pa9dfOkOY6U5xOPUNlwWDngtz5A_kuHgA8OHqEIcP44qYGtC0QNwgZ4bqPJlSCTDlB_XXDPe3NSInDw5xsvxv8wr8-iahY83wg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://ddpoc.com/DVB-2025-9003.html
- http://cn-sec.com/archives/4147832.html
- https://www.libaisec.com/1654.html
---

# 锐捷EWEB路由器 timeout.php任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WcBomuEFrb20pa9dfOkOY6U5xOPUNlwWDngtz5A_kuHgA8OHqEIcP44qYGtC0QNwgZ4bqPJlSCTDlB_XXDPe3NSInDw5xsvxv8wr8-iahY83wg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：锐捷EWEB路由器
- **收录日期**：2025-03-24
- **PoC 状态**：Not yet public

## 描述

锐捷EWEB路由器通常运行锐捷自研的RGNOS操作系统，这是一个基于Linux内核开发的网络操作系统，专为锐捷网络设备设计，具备高效的路由、交换、安全和管理功能。锐捷EWEB路由器/timeout.php接口存在任意文件上传，导致系统可被上传可执行文件进行远程shell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%E8%B7%AF%E7%94%B1%E5%99%A8/%E9%94%90%E6%8D%B7EWEB%E8%B7%AF%E7%94%B1%E5%99%A8timeout.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/ruijieweb-system_pi-timeout-rce.html
- https://ddpoc.com/DVB-2025-9003.html
- http://cn-sec.com/archives/4147832.html
- https://www.libaisec.com/1654.html
