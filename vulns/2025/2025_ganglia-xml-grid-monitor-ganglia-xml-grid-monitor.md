---
title: 'ganglia-xml-grid-monitor: Ganglia XML Grid Monitor'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ganglia-xml-grid-monitor
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/ganglia-xml-grid-monitor.yaml
biupoc_url: https://poc.biu.life/ti/c_vKEpvAQk_vu5es3Xp1RqVJhEsT7scCKijfF8apTBIKGZhEG8yuadMShZh3iXJrcVhjinOyiSlr64ZujAFLtA
references:
- https://en.wikipedia.org/wiki/Ganglia_(software)
- https://github.com/ganglia
- https://s4e.io/tools/ganglia-xml-grid-monitor-scanner
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-office-suite-remote-code-execution-vulnerability-kb3178710_23895
- https://nmap.org/nsedoc/scripts/ganglia-info.html
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/ganglia-xml-grid-monitor.yaml
- https://sourceforge.net/projects/ganglia/
- http://ganglia.info/
- https://www.digitalocean.com/community/tutorials/introduction-to-ganglia-on-ubuntu-14-04
- https://www.cluster.uy/ganglia/
---

# ganglia-xml-grid-monitor: Ganglia XML Grid Monitor

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c_vKEpvAQk_vu5es3Xp1RqVJhEsT7scCKijfF8apTBIKGZhEG8yuadMShZh3iXJrcVhjinOyiSlr64ZujAFLtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ganglia-xml-grid-monitor
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ganglia is a scalable distributed monitoring system for high-performance computing systems such as clusters and Grids.

## PoC

```yaml
id: ganglia-xml-grid-monitor

info:
  name: Ganglia XML Grid Monitor
  author: geeknik
  severity: low
  description: Ganglia is a scalable distributed monitoring system for high-performance computing systems such as clusters and Grids.
  reference:
    - http://ganglia.info/
  metadata:
    max-request: 1
  tags: ganglia,network,misconfig,tcp,discovery

tcp:
  - inputs:
      - data: "\r\n"

    host:
      - "{{Hostname}}"
    port: 8649
    read-size: 2048

    matchers:
      - type: word
        words:
          - "<!DOCTYPE GANGLIA_XML"
          - "<!ATTLIST"
          - "<!ELEMENT"
        condition: and
# digest: 4a0a0047304502201880c1f46872b8c7fead44b8b039c53a96ec2b2e83748987acb7f4a27dab6b6a02210093e7e26b6afe4d545570643a8fb5f030379138aeb312014c4a36dabc248e6c54:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ganglia-xml-grid-monitor-ganglia-xml-grid-monitor.yaml`](../../pocs/2025/2025_ganglia-xml-grid-monitor-ganglia-xml-grid-monitor.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/misconfig/ganglia-xml-grid-monitor.yaml
- https://en.wikipedia.org/wiki/Ganglia_(software)
- https://github.com/ganglia
- https://s4e.io/tools/ganglia-xml-grid-monitor-scanner
- https://pentest-tools.com/vulnerabilities-exploits/microsoft-office-suite-remote-code-execution-vulnerability-kb3178710_23895
- https://nmap.org/nsedoc/scripts/ganglia-info.html
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/ganglia-xml-grid-monitor.yaml
- https://sourceforge.net/projects/ganglia/
- http://ganglia.info/
- https://www.digitalocean.com/community/tutorials/introduction-to-ganglia-on-ubuntu-14-04
- https://www.cluster.uy/ganglia/
