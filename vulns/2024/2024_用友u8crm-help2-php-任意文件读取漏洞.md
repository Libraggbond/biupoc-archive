---
title: 用友U8CRM help2.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 用友
product: 用友U8+
published: '2024-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tvDPtH8F274mlZIx3tP9WJ0Do77-uv3oVuvw-ntDxE-PXNbnJ8QvqZHfylNr7nagxqkswEfOrH5IjJNCNWe-RSc-YEkO2n69PQ
references:
- https://juejin.cn/post/7317878585943228468
- https://www.ddpoc.com/DVB-2023-5770.html
- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BCRM_%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18370395
- https://blog.csdn.net/fushuang333/article/details/135464079
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdownloadfile.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/6775
- https://www.cnblogs.com/pursue-security/p/17685217.html
---

# 用友U8CRM help2.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tvDPtH8F274mlZIx3tP9WJ0Do77-uv3oVuvw-ntDxE-PXNbnJ8QvqZHfylNr7nagxqkswEfOrH5IjJNCNWe-RSc-YEkO2n69PQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：用友U8+
- **收录日期**：2024-02-21
- **PoC 状态**：Not yet public

## 描述

用友U8CRM help2.php 任意文件读取漏洞，攻击之可利用此漏洞获取服务器敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://juejin.cn/post/7317878585943228468
- https://www.ddpoc.com/DVB-2023-5770.html
- https://github.com/zan8in/pocwiki/blob/main/%E7%94%A8%E5%8F%8BCRM_%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/janepeak/p/18370395
- https://blog.csdn.net/fushuang333/article/details/135464079
- https://peiqi.wgpsec.org/wiki/oa/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20U8%20CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20getemaildata.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E5%AE%A2%E6%88%B7%E5%85%B3%E7%B3%BB%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdownloadfile.php%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/6775
- https://www.cnblogs.com/pursue-security/p/17685217.html
