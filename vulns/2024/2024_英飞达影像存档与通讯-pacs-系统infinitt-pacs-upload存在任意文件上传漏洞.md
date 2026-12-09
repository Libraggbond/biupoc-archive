---
title: 英飞达影像存档与通讯(PACS)系统INFINITT PACS Upload存在任意文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: ''
product: INFINITT PACS
published: '2024-06-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k-1AQmqHoXepI2MgnDqgX7JgDXj_oesZqh4W0Y4p9A0ELCv6Kd699ShykdndmfHHfXU0nVzNFILm28xmcoAXviU8hXVkDPzV1jeAzEFiNOjEysyRll3eefwoI5OmHamXuNIrn0n7dWnVi5he6820LqO0in14GWQ
references:
- https://www.ddpoc.com/DVB-2024-7255.html
---

# 英飞达影像存档与通讯(PACS)系统INFINITT PACS Upload存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k-1AQmqHoXepI2MgnDqgX7JgDXj_oesZqh4W0Y4p9A0ELCv6Kd699ShykdndmfHHfXU0nVzNFILm28xmcoAXviU8hXVkDPzV1jeAzEFiNOjEysyRll3eefwoI5OmHamXuNIrn0n7dWnVi5he6820LqO0in14GWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：INFINITT PACS
- **收录日期**：2024-06-11
- **PoC 状态**：Not yet public

## 描述

英飞达是一家专业开发医学影像系统的公司，成立于1994年，早年PACS产品双子星：EFILM和PiviewSTAR，其中PiviewSTAR为我公司产品。2011年于KOSDAQ上市。产品覆盖放射、超声、内镜、病理、电生理、放疗等所有检查医技科室，生态支持单院区、多院区、区域、医联体、集团化、移动端、云端、互联网应用。客户数量多，全球6000多客户的选择，美国中小医院KLAS排第一，台湾前二，日本前三，另有德国，英国，中东，巴西，东南亚等多个地区设有分公司。中国三甲医院数量前三，西南、西北区优质客户数量第一。INFINITTPACS Upload接口存在任意文件上传漏洞 ，攻击者可通过该漏洞获取服务器权限，严重甚至导致医院的敏感病人数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7255.html
