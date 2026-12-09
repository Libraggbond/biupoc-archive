---
title: 润乾报表 dataSphereServlet 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: ''
product: 润乾报表
published: '2024-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nquYZoUn6K3zg1-PIEez-HNyu9WMjRzxlI1d1rFl8GVcmNfwwMnwnpw3tfrx9T1D8bnumDFhvDrI6N6wpYAibw-Ok6bAsSCJz9tDyce4c4W0tw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815637432650080258
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
- https://6cloudtech.com/portal/article/index/id/1219.html
- https://www.ddpoc.com/DVB-2024-6850.html
- https://cn-sec.com/archives/3034809.html
- https://www.ddpoc.com/DVB-2025-10110.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/raqsoft/raqsoft-dataSphereServlet-lfi.yaml
- https://cn-sec.com/archives/3034803.html
---

# 润乾报表 dataSphereServlet 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nquYZoUn6K3zg1-PIEez-HNyu9WMjRzxlI1d1rFl8GVcmNfwwMnwnpw3tfrx9T1D8bnumDFhvDrI6N6wpYAibw-Ok6bAsSCJz9tDyce4c4W0tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：润乾报表
- **收录日期**：2024-07-29
- **PoC 状态**：Not yet public

## 描述

润乾报表存在任意文件读取漏洞，该漏洞是由于dataSphereServlet接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/ibaiw/2024Hvv/blob/main/%E6%B6%A6%E4%B9%BE%E6%8A%A5%E8%A1%A8dataSphereServlet%E6%8E%A5%E5%8F%A3%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1815637432650080258
- https://c.raqsoft.com.cn/article/1719456776914?p=1&m=0
- https://6cloudtech.com/portal/article/index/id/1219.html
- https://www.ddpoc.com/DVB-2024-6850.html
- https://cn-sec.com/archives/3034809.html
- https://www.ddpoc.com/DVB-2025-10110.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/raqsoft/raqsoft-dataSphereServlet-lfi.yaml
- https://cn-sec.com/archives/3034803.html
