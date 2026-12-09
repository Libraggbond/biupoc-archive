---
title: 万户OA /DocumentEdit.jsp 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户
published: '2022-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eQzgFCLwObGWOz7RLRUAGOkyy7cHNhlurZY5d2aKVh-Anz0mLE52csBeCpxg_ctbcWytDv9-zQFYXxx1N850z30bR1Qq9oim8xUvYnGmhW4v
references:
- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5168.html
- https://cn-sec.com/archives/3933657.html
- https://github.com/LittleBear4/OA-EXPTOOL/issues/18
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-063962
---

# 万户OA /DocumentEdit.jsp 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eQzgFCLwObGWOz7RLRUAGOkyy7cHNhlurZY5d2aKVh-Anz0mLE52csBeCpxg_ctbcWytDv9-zQFYXxx1N850z30bR1Qq9oim8xUvYnGmhW4v) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户
- **收录日期**：2022-09-02
- **PoC 状态**：Not yet public

## 描述

万户Ezoffice系统是一套基于jsp的oa系统，该系统基于J2EE架构技术的三层架构，完全采用B/S体系结构，广泛应用于各个行业。万户ezOFFICE协同办公系统DocumentEdit.jsp存在SQL注入漏洞。由于'DocumentID'参数缺乏过滤，允许攻击者利用漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Awesome-POC/blob/master/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://peiqi.wgpsec.org/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7%20ezOFFICE%20DocumentEdit.jsp%20SQL%E6%B3%A8%E5%85%A5.md
- https://www.ddpoc.com/DVB-2023-5168.html
- https://cn-sec.com/archives/3933657.html
- https://github.com/LittleBear4/OA-EXPTOOL/issues/18
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-063962
