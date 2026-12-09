---
title: 易思智能物流无人值守系统 SingleLogin 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 易思智能物流无人值守系统
published: '2024-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4bgmdj8zLk9WT9yGNIYRLuft5wwdnsJstF1M6tvouwjQ1p3on8dpc6HR-5LzLDLR4X7d1LqV8dyjTNRxzyCFBjlFTbiC8ZFmXrXe-Hv4ZlqhbUnsWSqMlmfZGd2zZNI0lA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9Flogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8410.html
- https://www.cn-sec.com/archives/3385952.html
- https://cn-sec.com/archives/3414805.html
- https://www.sxxdckj.com/cms/a/tai-yuan-yi-si-ruan-jian-ji-shu-you-xian-gong-si-zhi-neng-wu-liu-wu-ren-zhi-shou-xi-tong-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2023-99600.html
- https://www.yingjikeji.cn/sys-nd/672.html
- https://cn-sec.com/archives/3398172.html
- https://blog.csdn.net/xc_214/article/details/143566694
- https://www.ddpoc.com/DVB-2023-5483.html
- https://cn-sec.com/archives/3358048.html
- https://www.wlaqsys.com/
---

# 易思智能物流无人值守系统 SingleLogin 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4bgmdj8zLk9WT9yGNIYRLuft5wwdnsJstF1M6tvouwjQ1p3on8dpc6HR-5LzLDLR4X7d1LqV8dyjTNRxzyCFBjlFTbiC8ZFmXrXe-Hv4ZlqhbUnsWSqMlmfZGd2zZNI0lA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易思智能物流无人值守系统
- **收录日期**：2024-11-04
- **PoC 状态**：Not yet public

## 描述

易思无人值守智能物流系统是一款集成了人工智能、机器人技术和物联网技术的创新产品。2019之前的版本攻击者可通过sql注入漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9F/%E6%98%93%E6%80%9D%E6%99%BA%E8%83%BD%E7%89%A9%E6%B5%81%E6%97%A0%E4%BA%BA%E5%80%BC%E5%AE%88%E7%B3%BB%E7%BB%9Flogin%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8410.html
- https://www.cn-sec.com/archives/3385952.html
- https://cn-sec.com/archives/3414805.html
- https://www.sxxdckj.com/cms/a/tai-yuan-yi-si-ruan-jian-ji-shu-you-xian-gong-si-zhi-neng-wu-liu-wu-ren-zhi-shou-xi-tong-cun-zai-SQL-zhu-ru-lou-dong-CNVD-2023-99600.html
- https://www.yingjikeji.cn/sys-nd/672.html
- https://cn-sec.com/archives/3398172.html
- https://blog.csdn.net/xc_214/article/details/143566694
- https://www.ddpoc.com/DVB-2023-5483.html
- https://cn-sec.com/archives/3358048.html
- https://www.wlaqsys.com/
