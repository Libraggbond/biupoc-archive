---
title: 用友U8 Cloud /u8cloud/api/ SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RDdT1YwyJ-5xI7HgPx12mnb5UfitKKyeg-VDfFchBgvSHILKMUCSt8CKEA10lG-yacG3F3Bb6tHnbvKs8SHpxdABIg
references:
- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/2981.html
- https://cn-sec.com/archives/2724440.html
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://cloud.baidu.com/article/2774217
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://www.ihonker.com/thread-32826-1-1.html
- https://juejin.cn/post/7317844669228302371
- https://cn-sec.com/archives/2676212.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386207.html
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8_Cloud-base64%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2678606.html
---

# 用友U8 Cloud /u8cloud/api/ SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RDdT1YwyJ-5xI7HgPx12mnb5UfitKKyeg-VDfFchBgvSHILKMUCSt8CKEA10lG-yacG3F3Bb6tHnbvKs8SHpxdABIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-04-29
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud /u8cloud/api/存在SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_45790890/article/details/141966895
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MeasureQResultAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ufida168.com/case_detail/2981.html
- https://cn-sec.com/archives/2724440.html
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://cloud.baidu.com/article/2774217
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://starmap.dbappsecurity.com.cn/info/7219
- https://xxhglzx.ayit.edu.cn/info/1019/1269.htm
- https://www.ihonker.com/thread-32826-1-1.html
- https://juejin.cn/post/7317844669228302371
- https://cn-sec.com/archives/2676212.html
- https://mrxn.net/jswz/yonyou-u8cloud-MARosterPhotoServlet-sqli.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3386207.html
- https://comate.baidu.com/zh/page/vj2gzmux9gm
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8_Cloud-base64%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2678606.html
