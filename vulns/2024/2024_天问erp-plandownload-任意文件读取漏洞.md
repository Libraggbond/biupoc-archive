---
title: 天问ERP PlanDownLoad 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: 天问
product: 天问ERP
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IUU4xH5UXjOpsI7kTP5LKRRkrY2aIPwlyeD2X3PmTE6ehjDUEeDowsDg28LNQMXPycDWQlnfASRxm7NZDKZG69iHhmv6UIkC74o
references:
- https://www.ddpoc.com/DVB-2024-7664.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/tianwen/tianwen-erp-lfi.yaml
- https://www.sxxdckj.com/cms/a/cheng-du-tian-wen-hu-lian-ke-ji-you-xian-gong-si-tian-wen-wu-ye-erp-xi-tong-cun-zai-ren-yi-wen-jian-du-qu-lou-dong-CNVD-2024-36506.html
- https://cn-sec.com/archives/3086020.html
- https://www.secevery.com/toBugInfo?id=1815999821664919554
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FContractDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
---

# 天问ERP PlanDownLoad 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IUU4xH5UXjOpsI7kTP5LKRRkrY2aIPwlyeD2X3PmTE6ehjDUEeDowsDg28LNQMXPycDWQlnfASRxm7NZDKZG69iHhmv6UIkC74o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：天问ERP
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

天问ERP存在任意文件读取漏洞，该漏洞是由于PlanDownLoad接口对用户发送的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7664.html
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/tianwen/tianwen-erp-lfi.yaml
- https://www.sxxdckj.com/cms/a/cheng-du-tian-wen-hu-lian-ke-ji-you-xian-gong-si-tian-wen-wu-ye-erp-xi-tong-cun-zai-ren-yi-wen-jian-du-qu-lou-dong-CNVD-2024-36506.html
- https://cn-sec.com/archives/3086020.html
- https://www.secevery.com/toBugInfo?id=1815999821664919554
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9F/%E5%A4%A9%E9%97%AE%E7%89%A9%E4%B8%9AERP%E7%B3%BB%E7%BB%9FContractDownLoad%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
