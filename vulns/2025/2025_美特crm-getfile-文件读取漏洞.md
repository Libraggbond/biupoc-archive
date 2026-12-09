---
title: 美特CRM /getFile 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 美特
product: 美特CRM
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O0XUFEEMLBVzB2K8PzQ5kma9l5Ng99XDHpS_OBzGxwKiXe_Z_6Q5qo7tI3aEYTyROnVGZ-mCSbNbXnAWalJzFg
references:
- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12262
- https://cloud.tencent.com/developer/article/2651910
---

# 美特CRM /getFile 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O0XUFEEMLBVzB2K8PzQ5kma9l5Ng99XDHpS_OBzGxwKiXe_Z_6Q5qo7tI3aEYTyROnVGZ-mCSbNbXnAWalJzFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：美特CRM
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

美特CRM系统的 /getFile 接口存在任意文件读取漏洞。该接口通过 p 参数接收 AES-128-ECB-PKCS5Padding 加密后的文件路径JSON（Hex格式），攻击者可通过对目标文件路径JSON加密，构造恶意请求读取服务器敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-getFile-rce-fileread.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.wlaqsys.com/archives/12262
- https://cloud.tencent.com/developer/article/2651910
