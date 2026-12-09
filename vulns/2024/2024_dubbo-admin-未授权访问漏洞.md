---
title: Dubbo Admin 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Dubbo Admin
published: '2024-12-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lb58-1aNJmA_xQOx2g2UT7YRFyhwmmCMNJN-mJIqK8NFn5bNiQPN_MPtZnWF52miR5zpdPo25RjKqJXw
references:
- https://blog.csdn.net/weixin_51486050/article/details/159614797
- https://avd.aliyun.com/detail?id=AVD-02021-0093
- https://github.com/zan8in/wy876-POC/blob/main/Apache/Apache%20Dubbo-admin-authorized-bypass%20(CNVD-2023-96546).md
- https://www.anquanke.com/post/id/289868
- https://avd.aliyun.com/detail?id=AVD-02021-0094
- https://www.ddpoc.com/DVB-2024-6205.html
- https://dubbo.apache.org/zh-cn/overview/notices/
- https://github.com/Sec-Fork/POC-20240918/blob/main/Apache/Apache%20Dubbo-admin-authorized-bypass%20(CNVD-2023-96546).md
- https://dubbo.apache.org/en/overview/notices/
---

# Dubbo Admin 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lb58-1aNJmA_xQOx2g2UT7YRFyhwmmCMNJN-mJIqK8NFn5bNiQPN_MPtZnWF52miR5zpdPo25RjKqJXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Dubbo Admin
- **收录日期**：2024-12-09
- **PoC 状态**：Not yet public

## 描述

Dubbo Admin 控制中心存在未授权访问漏洞. dubbo-admin 0.1及0.2版本不支持登录验证，若端口对外开放，未授权用户可直接获取数据库中所有信息，造成严重的信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/weixin_51486050/article/details/159614797
- https://avd.aliyun.com/detail?id=AVD-02021-0093
- https://github.com/zan8in/wy876-POC/blob/main/Apache/Apache%20Dubbo-admin-authorized-bypass%20(CNVD-2023-96546).md
- https://www.anquanke.com/post/id/289868
- https://avd.aliyun.com/detail?id=AVD-02021-0094
- https://www.ddpoc.com/DVB-2024-6205.html
- https://dubbo.apache.org/zh-cn/overview/notices/
- https://github.com/Sec-Fork/POC-20240918/blob/main/Apache/Apache%20Dubbo-admin-authorized-bypass%20(CNVD-2023-96546).md
- https://dubbo.apache.org/en/overview/notices/
