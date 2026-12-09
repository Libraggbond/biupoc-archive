---
title: 网神 SecGate 3600 防火墙 app /?g=obj_app_upfile 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 网神SecGate3600
published: '2023-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SVs_er9XiPtiyL5bHj53XLdyEJb7Ayx5rFAFIWTvm9eVHe5jK99nZqHbeilfCQjDUi2eY6M-YTsO7FxUxWDKHToht9Ar7t0-dFg1Chr-cRKCm1krtm1RZs40hfoE9HxG_yo-7Z240_4
references:
- https://github.com/ibaiw/2023Hvv/blob/main/%E7%BD%91%E7%A5%9E%20SecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99%20obj_app_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17664417.html
- https://zhuanlan.zhihu.com/p/649148871
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.9/%E7%BD%91%E7%A5%9ESecGate3600%E9%98%B2%E7%81%AB%E5%A2%99obj_app_upfile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://blog.csdn.net/qq_39342001/article/details/136778933
- https://rivers.chaitin.cn/vuldb/21401eb1-5210-43b6-843c-2910c5d54f7d
- https://www.ddpoc.com/DVB-2023-4643.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%BD%91%E7%A5%9E-SecGate-3600-%E9%98%B2%E7%81%AB%E5%A2%99-obj_app_upfile-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://pentest-tools.com/vulnerabilities-exploits/secgate-3600-firewall-obj-app-upfile-arbitrary-file-upload_28989
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/secworld/secgate-3600-file-upload.yaml
---

# 网神 SecGate 3600 防火墙 app /?g=obj_app_upfile 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SVs_er9XiPtiyL5bHj53XLdyEJb7Ayx5rFAFIWTvm9eVHe5jK99nZqHbeilfCQjDUi2eY6M-YTsO7FxUxWDKHToht9Ar7t0-dFg1Chr-cRKCm1krtm1RZs40hfoE9HxG_yo-7Z240_4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：网神SecGate3600
- **收录日期**：2023-06-12
- **PoC 状态**：Not yet public

## 描述

网神SecGate 3600 防火墙（以下简称“防火墙”）是基于网神自主研发的SecOS安全系统, 并结合在防火墙产品上多年技术、经验积累的基础上研发的, 专门为政府、教育、金融、能源、军队、运营商、大中小型企业等用户的网络出口打造的高性能防火墙系统。防火墙可灵活部署在各种网络应用环境的边界，提供状态检测、NAT、VPN、IPS、行为管理、流量控制、用户认证等综合安全功能。防火墙采用了高性能、高稳定性的多核硬件架构，接口支持扩展，为用户提供高效、稳定、可扩展的安全保障，网神 SecGate 3600 防火墙 obj_app_upfile接口存在任意文件上传漏洞，攻击者通过构造特殊请求包即可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2023Hvv/blob/main/%E7%BD%91%E7%A5%9E%20SecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99%20obj_app_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17664417.html
- https://zhuanlan.zhihu.com/p/649148871
- https://github.com/emadshanab/goby-POC3/blob/master/2023HW/2023.8.9/%E7%BD%91%E7%A5%9ESecGate3600%E9%98%B2%E7%81%AB%E5%A2%99obj_app_upfile%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.py
- https://blog.csdn.net/qq_39342001/article/details/136778933
- https://rivers.chaitin.cn/vuldb/21401eb1-5210-43b6-843c-2910c5d54f7d
- https://www.ddpoc.com/DVB-2023-4643.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E7%BD%91%E7%A5%9E-SecGate-3600-%E9%98%B2%E7%81%AB%E5%A2%99-obj_app_upfile-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://pentest-tools.com/vulnerabilities-exploits/secgate-3600-firewall-obj-app-upfile-arbitrary-file-upload_28989
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/secworld/secgate-3600-file-upload.yaml
