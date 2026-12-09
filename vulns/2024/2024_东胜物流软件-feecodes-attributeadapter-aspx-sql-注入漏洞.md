---
title: 东胜物流软件 /FeeCodes/AttributeAdapter.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aZo7kDHboFZzhAj_H0gD4Clo_uJBJ6hAUrTDgOaSuneF20OOHzQA1TQ9ceQvxdqauAmLMYQkewiOI_T_7X8ruQKZWsyOA9wACtKYeWPu5p5qbgN5lVvKWkdr-7Bb8Q
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6AttributeAdapter.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3364783.html
- https://ddpoc.com/DVB-2024-8419.html
- http://cn-sec.com/archives/3362489.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.yingjikeji.cn/sys-nd/665.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://idocdown.com/app/articles/blogs/detail/11151
---

# 东胜物流软件 /FeeCodes/AttributeAdapter.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aZo7kDHboFZzhAj_H0gD4Clo_uJBJ6hAUrTDgOaSuneF20OOHzQA1TQ9ceQvxdqauAmLMYQkewiOI_T_7X8ruQKZWsyOA9wACtKYeWPu5p5qbgN5lVvKWkdr-7Bb8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是青岛东胜伟业软件有限公司一款集订单管理、仓库管理、运输管理等多种功能于一体的物流管理软件。该公司初创于2004年11月（前身为青岛景宏物流信息技术有限公司），专注于航运物流相关环节的产品和服务。东胜物流信息管理系统货代版采用MS-SQLserver大型数据库，结合B/S+C/S的程序架构，流程简捷、严密、灵活，功能强大。具有良好的口碑和广泛的覆盖率。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6AttributeAdapter.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3364783.html
- https://ddpoc.com/DVB-2024-8419.html
- http://cn-sec.com/archives/3362489.html
- https://starmap.dbappsecurity.com.cn/info/7130
- https://www.yingjikeji.cn/sys-nd/665.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6/%E4%B8%9C%E8%83%9C%E7%89%A9%E6%B5%81%E8%BD%AF%E4%BB%B6GetDataListCA%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://idocdown.com/app/articles/blogs/detail/11151
