---
title: 全程云 /OA/common/mod/ajax.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 全程云
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fZqR2y8a13q9ncpvnAJGbo3zMA5zT-UgpvlJM7vnhkXuDiOO-UNKbPb7VGu-xwFz6VDbFKY_703DbH1FlrBEkHFGDuw4uSh0NJQsnNun
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA__ajax.ashxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/334/
- https://cn-sec.com/archives/2370918.html
- https://blog.csdn.net/waxcj/article/details/135420362
- https://stack.chaitin.com/poc/detail/4663
- https://cn-sec.com/archives/2373418.html
---

# 全程云 /OA/common/mod/ajax.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fZqR2y8a13q9ncpvnAJGbo3zMA5zT-UgpvlJM7vnhkXuDiOO-UNKbPb7VGu-xwFz6VDbFKY_703DbH1FlrBEkHFGDuw4uSh0NJQsnNun) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：全程云
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

全程云OA为企业提供日常办公管理、公文管理、工作请示、汇报、档案、知识体系、预算控制等26个功能，超过100多个子模块。为企业内部提供高效、畅通的信息渠道，同时也能大力推动公司信息系统发展，提高企业的&nbsp;办公自动化&nbsp;程度和综合管理水平，加快企业信息的流通，提高企业市场竞争能力。由于全程云&nbsp;oa办公系统&nbsp;ajax.ashx页面参数过滤不当，导致存在sql注入漏洞，未授权的攻击者可利用该漏洞获取数据库中的敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA__ajax.ashxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/334/
- https://cn-sec.com/archives/2370918.html
- https://blog.csdn.net/waxcj/article/details/135420362
- https://stack.chaitin.com/poc/detail/4663
- https://cn-sec.com/archives/2373418.html
