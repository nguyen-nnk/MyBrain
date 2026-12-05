"""Reusable frame-domain rules from R01 synthetic tests. Pure Python; no rendering."""
def source_indices(duration_frames, period_frames, exit_phase=0):
    if duration_frames < 1 or period_frames < 1:
        raise ValueError("Positive integer frame counts required")
    return [(exit_phase-duration_frames+i)%period_frames for i in range(duration_frames)]

def endpoints_compatible(duration_frames, period_frames, entry_phase=0, exit_phase=0):
    return (entry_phase+duration_frames-exit_phase)%period_frames == 0

def trim_handles(core_frames, source_head, source_tail, keep_head, keep_tail):
    if core_frames < 1 or not (0<=keep_head<=source_head and 0<=keep_tail<=source_tail):
        raise ValueError("Invalid handles")
    return {"source_in": source_head-keep_head, "source_out_exclusive":source_head+core_frames+keep_tail, "core_offset":keep_head}

if __name__ == "__main__":
    for d in range(1,3001):
        idx=source_indices(d,400)
        assert idx[-1]==399 and len(idx)==d
        assert all((b-a)%400==1 for a,b in zip(idx,idx[1:]))
    assert not endpoints_compatible(1075,400)
    assert trim_handles(75,50,50,10,35)=={"source_in":40,"source_out_exclusive":160,"core_offset":10}
    print("frame-domain tests passed")
