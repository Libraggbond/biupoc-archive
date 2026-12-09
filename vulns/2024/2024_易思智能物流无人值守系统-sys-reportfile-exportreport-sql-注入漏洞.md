---
title: 易思智能物流无人值守系统 /Sys_ReportFile/ExportReport SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 易思智能物流无人值守系统
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aK5dSOSqOV6FNJo4MwwtWFrxMgqaheAwnSL94O59HWD85s87fsxlRofqZagqMwe4kRH9sd4LlUSQLomocIZDDLz2KU8u_USEzRvP4cq3T52hhiKpBjbi32XceTZl_tXzmeJY_b-cf6o
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9FExportReport%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3358048.html
- https://www.ddpoc.com/DVB-2023-5448.html
- https://cn-sec.com/archives/3394353.html
- https://cn-sec.com/archives/3414805.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9FExportReport%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sxxdckj.com/cms/a/tai-yuan-yi-si-ruan-jian-ji-shu-you-xian-gong-si-zhi-neng-wu-liu-wu-ren-zhi-shou-xi-tong-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2023-99600.html
- https://cn-sec.com/archives/3386181.html
---

# 易思智能物流无人值守系统 /Sys_ReportFile/ExportReport SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aK5dSOSqOV6FNJo4MwwtWFrxMgqaheAwnSL94O59HWD85s87fsxlRofqZagqMwe4kRH9sd4LlUSQLomocIZDDLz2KU8u_USEzRvP4cq3T52hhiKpBjbi32XceTZl_tXzmeJY_b-cf6o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易思智能物流无人值守系统
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

易思无人值守智能物流系统‌是一款集成了人工智能、机器人技术和物联网技术的创新产品。它能够自主完成货物存储、检索、分拣、装载以及配送等物流作业，帮助企业实现无人值守的智能物流运营，提高效率、降低成本，为现代物流行业带来新的发展机遇。该系统旨在为流程生产企业提供原料采购、产成品销售及厂内物流的统一管控智能信息化平台，通过全企业产供销业务的集成管理，实现无人值守计量、降本增效、机器替代人工，优化物流资源管控体系。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9FExportReport%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3358048.html
- https://www.ddpoc.com/DVB-2023-5448.html
- https://cn-sec.com/archives/3394353.html
- https://cn-sec.com/archives/3414805.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9FExportReport%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.sxxdckj.com/cms/a/tai-yuan-yi-si-ruan-jian-ji-shu-you-xian-gong-si-zhi-neng-wu-liu-wu-ren-zhi-shou-xi-tong-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2023-99600.html
- https://cn-sec.com/archives/3386181.html
