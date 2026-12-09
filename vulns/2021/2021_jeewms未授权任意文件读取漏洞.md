---
title: JEEWMS未授权任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: jeewms
product: JeeWMS
published: '2021-07-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Xc_9FDE6EI13atqWH9qLPbOHaCP9p8U4hYLO9a4Psefjw-gvUF6rByQAV8nkT9kdmlg8edZaE9AjBDtOkII6ViMP
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/JEEWMS%20%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/JEEWMS%20%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%92%8C%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.ddpoc.com/DVB-2021-2636.html
- https://www.cnblogs.com/LeouMaster/p/18200402
- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hmesed/p/16258754.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/I8YN90
- https://avd.aliyun.com/detail?id=AVD-2024-27765
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/JEEWMS_Arbitrary_File_Read_Vulnerability.go
- https://cn-sec.com/archives/tag/jeewms
---

# JEEWMS未授权任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Xc_9FDE6EI13atqWH9qLPbOHaCP9p8U4hYLO9a4Psefjw-gvUF6rByQAV8nkT9kdmlg8edZaE9AjBDtOkII6ViMP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：JeeWMS
- **收录日期**：2021-07-07
- **PoC 状态**：Not yet public

## 描述

JEEWMS 是基于JAVA的WEB后台，基于ANDROID开发的，适用于第三方物流仓储企业、自营仓储等范围的系统。经检测JEEWMS存在未授权任意文件读取漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/JEEWMS%20%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://github.com/SexyBeast233/SecBooks/blob/main/%E3%80%90%E5%85%AC%E4%BC%97%E5%8F%B7%E6%96%87%E7%AB%A0%E3%80%91bugs/JEEWMS%20%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%92%8C%E6%9C%AA%E6%8E%88%E6%9D%83%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://www.ddpoc.com/DVB-2021-2636.html
- https://www.cnblogs.com/LeouMaster/p/18200402
- https://github.com/adysec/POC/blob/main/wpoc/JEEWMS/JEEWMS%E4%BB%93%E5%BA%93%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/hmesed/p/16258754.html
- https://gitee.com/erzhongxmu/JEEWMS/issues/I8YN90
- https://avd.aliyun.com/detail?id=AVD-2024-27765
- https://github.com/emadshanab/goby-poc1/blob/goby-poc/JEEWMS_Arbitrary_File_Read_Vulnerability.go
- https://cn-sec.com/archives/tag/jeewms
