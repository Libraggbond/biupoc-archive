---
title: 百卓 Smart S45F /importexport.php sql参数 远程命令执行漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: Smart S45F
published: '2023-09-11 23:13:37'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/udrhxV0ilOoT7TEeBezDWuSiz0PP-lRe-ITNbDanH48UD1kzyQceuq3mqbFXTDERyHv2Q-YJuIyeBo_yAXVnFWEhJyXeep6Uz5TmQ2SLo-ytt7CbrkkBVUt8vZsfepA
references:
- https://peiqi.wgpsec.org/wiki/iot/%E7%99%BE%E5%8D%93/%E7%99%BE%E5%8D%93%20Smart%20importhtml.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/m0_64366018/article/details/135602512
- https://cn-sec.com/archives/2025613.html
- https://avd.aliyun.com/detail?id=AVD-2023-4873
- https://nvd.nist.gov/vuln/detail/CVE-2023-4745
- https://vuldb.com/vuln/239358
- https://www.ddpoc.com/DVB-2021-2774.html
- https://github.com/cugerQDHJ/cve/blob/main/rce.md
- https://avd.aliyun.com/detail?id=AVD-2023-4745
- https://stack.chaitin.com/vuldb/detail/31272e19-c663-4442-8f0d-fb933d920264
---

# 百卓 Smart S45F /importexport.php sql参数 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/udrhxV0ilOoT7TEeBezDWuSiz0PP-lRe-ITNbDanH48UD1kzyQceuq3mqbFXTDERyHv2Q-YJuIyeBo_yAXVnFWEhJyXeep6Uz5TmQ2SLo-ytt7CbrkkBVUt8vZsfepA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Smart S45F
- **收录日期**：2023-09-11 23:13:37
- **PoC 状态**：Not yet public

## 描述

Beijing Baichuo Smart S45F Multi-Service Secure Gateway Intelligent Management Platform是中国Beijing Baichuo公司的一个多业务安全网关智能管理平台。 Beijing Baichuo Smart S45F Multi-Service Secure Gateway Intelligent Management Platform 存在操作系统命令注入漏洞，该漏洞源于通过 /importexport.php 的 sql 参数可以导致操作系统注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://peiqi.wgpsec.org/wiki/iot/%E7%99%BE%E5%8D%93/%E7%99%BE%E5%8D%93%20Smart%20importhtml.php%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.html
- https://blog.csdn.net/m0_64366018/article/details/135602512
- https://cn-sec.com/archives/2025613.html
- https://avd.aliyun.com/detail?id=AVD-2023-4873
- https://nvd.nist.gov/vuln/detail/CVE-2023-4745
- https://vuldb.com/vuln/239358
- https://www.ddpoc.com/DVB-2021-2774.html
- https://github.com/cugerQDHJ/cve/blob/main/rce.md
- https://avd.aliyun.com/detail?id=AVD-2023-4745
- https://stack.chaitin.com/vuldb/detail/31272e19-c663-4442-8f0d-fb933d920264
