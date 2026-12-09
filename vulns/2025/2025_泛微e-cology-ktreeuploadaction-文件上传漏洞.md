---
title: 泛微E-Cology ktreeuploadaction 文件上传漏洞
cve: ''
severity: 严重
type: 任意文件上传
vendor: 泛微
product: 泛微E-Cology
published: '2025-04-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HZAiYvkp3sDH-5ti4oGAjbXthQ-cMiM5u1dv2MKcY1JCR5-p5rLE4bELKjdeCYB389pdruFs7Sdp01mifU15QjufRRpFubUIGGWs9JDA
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-cology-KtreeUploadAction-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2989100.html
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://cn-sec.com/archives/1179136.html
- https://ddpoc.com/DVB-2025-9098.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/weaver/ecology/weaver-ecology-ktreeuploadaction-file-upload.yaml
- https://avd.aliyun.com/detail?id=AVD-2022-1360864
- https://blog.csdn.net/maverickpig/article/details/117290372
---

# 泛微E-Cology ktreeuploadaction 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HZAiYvkp3sDH-5ti4oGAjbXthQ-cMiM5u1dv2MKcY1JCR5-p5rLE4bELKjdeCYB389pdruFs7Sdp01mifU15QjufRRpFubUIGGWs9JDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：任意文件上传
- **影响产品**：泛微E-Cology
- **收录日期**：2025-04-23
- **PoC 状态**：Not yet public

## 描述

泛微E-Cology存在文件上传漏洞，攻击者可以通过该漏洞上传恶意脚本文件到服务器中，通过访问该恶意文件从而执行文件中的恶意代码，进而获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E6%B3%9B%E5%BE%AEOA-E-cology-KtreeUploadAction-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://cn-sec.com/archives/2989100.html
- https://rivers.chaitin.cn/blog/cqli76h0lnec5jjug6hg
- https://cn-sec.com/archives/1179136.html
- https://ddpoc.com/DVB-2025-9098.html
- https://github.com/ahisec/nuclei-tps/blob/main/http/vulnerabilities/weaver/ecology/weaver-ecology-ktreeuploadaction-file-upload.yaml
- https://avd.aliyun.com/detail?id=AVD-2022-1360864
- https://blog.csdn.net/maverickpig/article/details/117290372
