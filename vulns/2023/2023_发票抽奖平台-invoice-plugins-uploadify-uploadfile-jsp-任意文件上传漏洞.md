---
title: 发票抽奖平台 /Invoice/plugins/uploadify/uploadFile.jsp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 发票抽奖平台
published: '2023-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jxKEvlCcIUiucZ3192fr70ejgnDiitdSHsmfVd6n7_nCOAr9pduKIWLx1AXYDe3ghTSjvPxLKt7WquS4g_8vICu4z5UfSFOLK13EUWVsiSQjj7n9NoURG6Mfis_DmCnInzKAk4m9KzHHcuqr
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FH%20Admin/FH%20Admin%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/2181284.html
---

# 发票抽奖平台 /Invoice/plugins/uploadify/uploadFile.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jxKEvlCcIUiucZ3192fr70ejgnDiitdSHsmfVd6n7_nCOAr9pduKIWLx1AXYDe3ghTSjvPxLKt7WquS4g_8vICu4z5UfSFOLK13EUWVsiSQjj7n9NoURG6Mfis_DmCnInzKAk4m9KzHHcuqr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：发票抽奖平台
- **收录日期**：2023-08-20
- **PoC 状态**：Not yet public

## 描述

发票抽奖平台存在默认的测试账号，文件 /Invoice/plugins/uploadify/uploadFile.jsp可以上传任意文件，登陆后台后即可上传 jsp 文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/FH%20Admin/FH%20Admin%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/
- https://cn-sec.com/archives/2181284.html
