---
title: 用友NC importTemplate XML实体注入（XXE）漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 用友
product: 用友NC
published: '2025-09-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7iAsrHkiZM6-q4ufJwlI3uzDUBH1yDH6Xh_SQTK0-dsyrVWPl6lRyh4zJ6uMHzPnQV0liaFwJk6J1ftcpmE7ks6AHygJBZ2PLSa5b_5ldqT7
references:
- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://ddpoc.com/DVB-2025-10102.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bnc
- https://mdr.skyeye.qianxin.com/forum/topic/48/articles?page=4
---

# 用友NC importTemplate XML实体注入（XXE）漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7iAsrHkiZM6-q4ufJwlI3uzDUBH1yDH6Xh_SQTK0-dsyrVWPl6lRyh4zJ6uMHzPnQV0liaFwJk6J1ftcpmE7ks6AHygJBZ2PLSa5b_5ldqT7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：用友NC
- **收录日期**：2025-09-01
- **PoC 状态**：Not yet public

## 描述

用友NC importTemplate 接口处存在XXE漏洞，未授权的攻击者可以通过此漏洞读取服务器上敏感文件，进一步利用可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-portaltemplate-importTemplate-xxe.html
- https://www.ufida168.com/case_detail/3064.html
- https://ddpoc.com/DVB-2025-10102.html
- https://github.com/j2ekim/YonyouNC_Tip
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bnc
- https://mdr.skyeye.qianxin.com/forum/topic/48/articles?page=4
