---
title: Elasticsearch Kibana 代码注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: elasticsearch
product: Elasticsearch
published: '2019-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S0VKMIGvfad7Lv1_uXhxTdIbPb9R04ZG82ceTlKHJB9ReTfouYwgNwr7uFXmik2yZ7OC0-bU2KTIWLp7bMUAm7T7
references:
- https://stack.chaitin.com/vuldb/detail/6f364bb4-a724-44ec-8c66-c24ab898ee65
- https://blog.csdn.net/yuanlirong22/article/details/146099333
- https://avd.aliyun.com/detail?id=AVD-2019-7610
- https://cve.imfht.com/poc_detail/bfc6b7b1b6e19ea2d971a8bdb9d2d51984064615
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Kibana-7.6.2-upgrade-assistant-telemetry-%E5%8E%9F%E5%9E%8B%E6%B1%A1%E6%9F%93%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2020-7012.md
- https://zgao.top/cve-2019-7609-elasticsearch-kibana-%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/4037215.html
- https://www.ddpoc.com/DVB-2021-1999.html
- https://nic.seu.edu.cn/info/1047/1167.htm
- https://blog.nsfocus.net/elastic-kibana/
- https://discuss.elastic.co/t/kibana-8-17-6-8-18-1-or-9-0-1-security-update-esa-2025-07/377868
- https://thehackernews.com/2025/03/elastic-releases-urgent-fix-for.html
- https://nvd.nist.gov/vuln/detail/cve-2025-25015
- https://discuss.elastic.co/t/kibana-8-17-3-8-16-6-security-update-esa-2025-06/375441
- https://nvd.nist.gov/vuln/detail/CVE-2024-12556
---

# Elasticsearch Kibana 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S0VKMIGvfad7Lv1_uXhxTdIbPb9R04ZG82ceTlKHJB9ReTfouYwgNwr7uFXmik2yZ7OC0-bU2KTIWLp7bMUAm7T7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Elasticsearch
- **收录日期**：2019-03-26
- **PoC 状态**：Not yet public

## 描述

Elasticsearch Kibana是荷兰Elasticsearch公司的一套开源的、基于浏览器的分析和搜索Elasticsearch仪表板工具。 Kibana 5.6.15之前版本和6.6.1之前版本中的Timelion visualizer存在安全漏洞。远程攻击者可通过发送请求利用该漏洞执行JavaScript代码并可能以Kibana进程权限执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6f364bb4-a724-44ec-8c66-c24ab898ee65
- https://blog.csdn.net/yuanlirong22/article/details/146099333
- https://avd.aliyun.com/detail?id=AVD-2019-7610
- https://cve.imfht.com/poc_detail/bfc6b7b1b6e19ea2d971a8bdb9d2d51984064615
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/Kibana-7.6.2-upgrade-assistant-telemetry-%E5%8E%9F%E5%9E%8B%E6%B1%A1%E6%9F%93%E5%AF%BC%E8%87%B4%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-CVE-2020-7012.md
- https://zgao.top/cve-2019-7609-elasticsearch-kibana-%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/4037215.html
- https://www.ddpoc.com/DVB-2021-1999.html
- https://nic.seu.edu.cn/info/1047/1167.htm
- https://blog.nsfocus.net/elastic-kibana/
- https://discuss.elastic.co/t/kibana-8-17-6-8-18-1-or-9-0-1-security-update-esa-2025-07/377868
- https://thehackernews.com/2025/03/elastic-releases-urgent-fix-for.html
- https://nvd.nist.gov/vuln/detail/cve-2025-25015
- https://discuss.elastic.co/t/kibana-8-17-3-8-16-6-security-update-esa-2025-06/375441
- https://nvd.nist.gov/vuln/detail/CVE-2024-12556
