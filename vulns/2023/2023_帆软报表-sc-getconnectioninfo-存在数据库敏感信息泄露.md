---
title: 帆软报表 sc_getconnectioninfo 存在数据库敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 帆软
product: 帆软FineReport报表
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C3oDrhfQRKaFIRV8JgUWo7v6VwxepwQ_WhGjyHQfhY_8_DPN3m73avuZLIkSN4WR13FyrVLp4cBz7xcZxBE5o_ftCJ5eL35pe5JO88VTrmHBzpKQxqO7rZdjJewd6w
references:
- https://blog.csdn.net/qq_35938621/article/details/124416155
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%202012%20%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
- https://cn-sec.com/archives/2217499.html
- https://blog.csdn.net/gaochao/article/details/153861209
- https://cn-sec.com/archives/3307469.html
- https://blog.csdn.net/weixin_51345872/article/details/126699712/
- https://blog.csdn.net/weixin_29322553/article/details/158246036
- https://blog.csdn.net/weixin_29324401/article/details/158672561
---

# 帆软报表 sc_getconnectioninfo 存在数据库敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C3oDrhfQRKaFIRV8JgUWo7v6VwxepwQ_WhGjyHQfhY_8_DPN3m73avuZLIkSN4WR13FyrVLp4cBz7xcZxBE5o_ftCJ5eL35pe5JO88VTrmHBzpKQxqO7rZdjJewd6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：帆软FineReport报表
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

帆软报表系统2012 ReportServer 存在数据库信息泄露漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_35938621/article/details/124416155
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8%202012%20%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E.md?hash=6b2qz0V8
- https://cn-sec.com/archives/2217499.html
- https://blog.csdn.net/gaochao/article/details/153861209
- https://cn-sec.com/archives/3307469.html
- https://blog.csdn.net/weixin_51345872/article/details/126699712/
- https://blog.csdn.net/weixin_29322553/article/details/158246036
- https://blog.csdn.net/weixin_29324401/article/details/158672561
